# TxVPN Config Manager

A separate Flutter Android utility for creating and sharing ZIP configuration packages.

## Included in ZIP v1
- `manifest.json`: package format/version, local config ID, display name, creation time, requested validity, quota, device count, and template status.
- `profile.conf`: a placeholder only; it contains no server endpoint, private key, account token, or password.

## Important limitations
ZIP v1 is a **template and metadata container**, not a working VPN profile or active subscription. The main TxVPN client does not yet import this custom ZIP format. The requested quota, expiry, and device count are descriptive values only; a trusted backend must issue a signed profile and enforce those limits. The existing VPN client sign-in and connection flow remains separate and must use the provider's supported authentication process.

Never place account passwords or private credentials in the package.

## Build
The repository Android workflow generates the Android platform project with Flutter and builds this app alongside TxVPN.
