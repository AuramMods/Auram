#import <AppKit/AppKit.h>
#include <signal.h>
#include <sys/sysctl.h>
#include <unistd.h>

static BOOL matches(pid_t pid, const char *argfile) {
    int selectors[] = {CTL_KERN, KERN_PROCARGS2, pid};
    char bytes[65536];
    size_t size = sizeof(bytes);
    if (pid < 1 || sysctl(selectors, 3, bytes, &size, NULL, 0) != 0 || size < sizeof(int)) return NO;
    int argc;
    memcpy(&argc, bytes, sizeof(argc));
    const char *end = bytes + size;
    const char *executable = bytes + sizeof(argc);
    const char *cursor = memchr(executable, '\0', end - executable);
    if (cursor == NULL) return NO;
    while (cursor < end && *cursor == '\0') cursor++;
    for (int i = 0; cursor < end && i < argc; i++) {
        const char *nul = memchr(cursor, '\0', end - cursor);
        if (nul == NULL) break;
        if (strcmp(cursor, argfile) == 0) return YES;
        cursor = nul + 1;
    }
    return NO;
}

int main(int argc, const char **argv) {
    if (argc != 3) return 2;
    @autoreleasepool {
        NSWorkspace *workspace = NSWorkspace.sharedWorkspace;
        __block BOOL activated = NO;
        void (^observe)(NSRunningApplication *) = ^(NSRunningApplication *app) {
            if (!activated && matches(app.processIdentifier, argv[1])) {
                activated = YES;
                kill(app.processIdentifier, SIGTERM);
                fprintf(stderr, "QA client PID %d activated and was stopped\n", app.processIdentifier);
            }
        };
        id subscription = [workspace.notificationCenter addObserverForName:NSWorkspaceDidActivateApplicationNotification
            object:nil queue:NSOperationQueue.mainQueue usingBlock:^(NSNotification *event) {
                observe(event.userInfo[NSWorkspaceApplicationKey]);
            }];
        puts("Watching for fixture foreground activation");
        fflush(stdout);
        while (!activated && ![NSFileManager.defaultManager fileExistsAtPath:@(argv[2])]) {
            @autoreleasepool {
                observe(workspace.frontmostApplication);
                [NSRunLoop.currentRunLoop runUntilDate:[NSDate dateWithTimeIntervalSinceNow:0.05]];
            }
        }
        [workspace.notificationCenter removeObserver:subscription];
        if (!activated) puts("QA client activations: 0");
        return activated ? 1 : 0;
    }
}
