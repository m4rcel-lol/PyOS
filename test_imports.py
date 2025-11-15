#!/usr/bin/env python3
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if os.name == 'nt':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

print("=" * 60)
print("PyOS Import Test")
print("=" * 60)
print()

modules = [
    ("Boot System", [
        "boot.boot_menu",
        "boot.boot_animation",
        "boot.login",
        "boot.setup_wizard",
        "boot.shell_boot"
    ]),
    ("System Services", [
        "system.config",
        "system.user_manager",
        "system.theming",
        "system.logger",
        "system.permissions"
    ]),
    ("Desktop Environment", [
        "desktop.environment"
    ]),
    ("Applications", [
        "desktop.apps.file_manager",
        "desktop.apps.settings",
        "desktop.apps.terminal",
        "desktop.apps.text_editor",
        "desktop.apps.about"
    ])
]

total = 0
passed = 0
failed = []

for category, module_list in modules:
    print(f"\n{category}:")
    print("-" * 60)
    for module_name in module_list:
        total += 1
        try:
            __import__(module_name)
            print(f"  ✓ {module_name}")
            passed += 1
        except Exception as e:
            print(f"  ✗ {module_name} - {e}")
            failed.append((module_name, e))

print()
print("=" * 60)
print(f"Results: {passed}/{total} modules imported successfully")
print("=" * 60)

if failed:
    print("\nFailed imports:")
    for module_name, error in failed:
        print(f"  - {module_name}: {error}")
    sys.exit(1)
else:
    print("\n✓ All modules imported successfully!")
    print("✓ PyOS is ready to run!")
    print("\nTo start PyOS, run:")
    print("  python main.py")
    sys.exit(0)
