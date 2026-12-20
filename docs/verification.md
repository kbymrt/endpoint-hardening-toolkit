# Validate and remediate
1. Take a snapshot of the isolated Windows test VM and export the current machine policy.
2. Check official Chrome Enterprise policy documentation for the installed version and understand each setting, especially download restrictions.
3. Review the report against a separately approved baseline. Missing values are failures relative to that baseline, not necessarily insecure defaults.
4. Apply approved settings using Group Policy or endpoint management, not by blindly overwriting unrelated registry values.
5. Reload Chrome policies and inspect effective policy status on chrome://policy. Verify intended user experience and exceptions.
6. Repeat the audit; capture redacted before/after results. Restore prior policies or the VM snapshot if functionality is affected.
