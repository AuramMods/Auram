#import <AppKit/AppKit.h>
#import <objc/runtime.h>

static BOOL (*setPolicy)(NSApplication *, SEL, NSApplicationActivationPolicy);
static BOOL (*activateRunning)(NSRunningApplication *, SEL, NSApplicationActivationOptions);

static BOOL keepBackgroundPolicy(NSApplication *app, SEL command, NSApplicationActivationPolicy requested) {
    if (requested != NSApplicationActivationPolicyProhibited) return NO;
    return setPolicy(app, command, requested);
}

static void ignoreActivation(NSApplication *app, SEL command) {}

static void ignoreForcedActivation(NSApplication *app, SEL command, BOOL force) {}

static BOOL preventSelfActivation(NSRunningApplication *app, SEL command, NSApplicationActivationOptions options) {
    if (app.processIdentifier == [NSRunningApplication currentApplication].processIdentifier) return NO;
    return activateRunning(app, command, options);
}

static IMP replaceMethod(Class type, SEL selector, IMP implementation) {
    Method method = class_getInstanceMethod(type, selector);
    return method ? method_setImplementation(method, implementation) : NULL;
}

// The JVM loads this agent in the disposable QA process before GLFW or AWT can initialize.
__attribute__((visibility("default")))
int Agent_OnLoad(void *vm, char *options, void *reserved) {
    @autoreleasepool {
        if (![NSThread isMainThread]) {
            fputs("AuramBliss QA activation guard requires -XstartOnFirstThread\n", stderr);
            return -1;
        }
        setPolicy = (void *)replaceMethod(NSApplication.class, @selector(setActivationPolicy:),
            (IMP)keepBackgroundPolicy);
        activateRunning = (void *)replaceMethod(NSRunningApplication.class, @selector(activateWithOptions:),
            (IMP)preventSelfActivation);
        replaceMethod(NSApplication.class, @selector(activate), (IMP)ignoreActivation);
        replaceMethod(NSApplication.class, @selector(activateIgnoringOtherApps:), (IMP)ignoreForcedActivation);
        NSApplication *app = [NSApplication sharedApplication];
        if (app.activationPolicy != NSApplicationActivationPolicyProhibited) {
            [app setActivationPolicy:NSApplicationActivationPolicyProhibited];
        }
        if (app.activationPolicy != NSApplicationActivationPolicyProhibited) {
            fputs("AuramBliss QA could not make the client a background application\n", stderr);
            return -1;
        }
        fputs("AuramBliss QA disabled AppKit activation\n", stderr);
    }
    return 0;
}
