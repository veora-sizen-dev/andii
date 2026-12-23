// Minimal toolchain probe (macOS/Xcode only): ARC + nil-safety habit.
#import <Foundation/Foundation.h>
int main(void) { @autoreleasepool { NSNumber *n = @(41); NSLog(@"%d", [n intValue] + 1); } return 0; } // expect 42
