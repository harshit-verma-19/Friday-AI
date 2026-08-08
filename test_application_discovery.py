from controllers.desktop.application.application_discovery import (
    ApplicationDiscovery,
)

discovery = ApplicationDiscovery()

applications = discovery.discover()

if not isinstance(applications, list):
    raise RuntimeError("Discovery did not return a list.")

if not applications:
    raise RuntimeError("No applications were discovered.")

for application in applications:

    if not application.name:
        raise RuntimeError("Application has no name.")

    if not application.executable:
        raise RuntimeError(f"{application.name} has no executable.")


print(f"\nDiscovered {len(applications)} application(s).")

for application in applications[:10]:

    print(f"- {application.name} " f"-> {application.executable}")

print("\nAPPLICATION DISCOVERY TEST PASSED")
