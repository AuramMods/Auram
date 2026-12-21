#include <jni.h>
#include <stdint.h>

#if defined(_WIN32)
#define GL_API __stdcall
#else
#define GL_API
#endif

typedef void (GL_API *draw_elements)(unsigned, unsigned, const void *);
typedef void (GL_API *indexed_elements)(unsigned, int, unsigned, const void *);

JNIEXPORT void JNICALL Java_Dispatch_indexed(JNIEnv *env, jclass type, jlong address, jint count) {
    indexed_elements draw = (indexed_elements)(uintptr_t)address;
    for (int index = 0; index < count; index++) {
        draw(4, 6, 0x1405, (const void *)(uintptr_t)(index * 24));
    }
}

JNIEXPORT void JNICALL Java_Dispatch_submit(JNIEnv *env, jclass type, jlong address, jint count) {
    draw_elements draw = (draw_elements)(uintptr_t)address;
    for (int index = 0; index < count; index++) {
        draw(4, 0x1405, (const void *)(uintptr_t)(index * 20));
    }
}
