# iOS — UIKit (legacy/interop) + Objective-C (maintenance only)

**Language/toolchain:** Swift/UIKit + Objective-C

## When to choose
- Maintaining existing UIKit codebases; bridging mature Obj-C SDKs (legacy payments/analytics).
- Incremental SwiftUI adoption inside UIKit shells (UIHostingController seams).

## When NOT to choose
- Greenfield UI (use SwiftUI module above).
- New Obj-C authoring — maintenance/interop only.

## Project scaffold
Existing Xcode project; Swift packages imported via bridging headers/SPM binary targets. No new Obj-C targets in scaffolds.

## Architecture pattern
MVP/MVVM in UIKit view controllers; coordinators for navigation; Obj-C confined to adapter layer behind Swift protocols.

## State management
Core Data + Keychain (E-06); NSUserDefaults never for secrets.

## Navigation
UINavigationController/coordinator stacks; Universal Links identical to SwiftUI module (H-02 registry).

## Networking
URLSession (Swift) / NSURLSession (Obj-C adapters); same C-03 generated models.

## Local storage
Keychain access groups; entitlement review for extensions.

## Dependency injection
Protocol injection; Obj-C factories hidden behind Swift protocols (interop contract § Phase 2).

## Testing
XCTest for UIKit controllers; Obj-C tests via XCTestCase; D-02 runner (macos).

## Security
Same E-01/E-02/E-03 gates; audit bridging headers for credential leakage.

## CI/CD
Same F-03 macos pipeline; legacy pods pinned (CocoaPods only with explicit decision, E8).

## Store release
Same F-01 TestFlight lane; watch legacy signing profiles in F-02 register.

## Skill integration

- Planning: A-01…A-06 · Contracts: B-01/B-06/B-07 · Scaffolds: B-02/B-03/B-04
- Build/test: C-01…C-06, D-01…D-08 · Security/privacy: E-01…E-07
- Release: F-01…F-06 · Operate: G-01…G-05 · Parity: H-01…H-04
