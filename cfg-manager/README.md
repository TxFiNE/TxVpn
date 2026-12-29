# TxVPN CFG Manager

A separate Flutter Android UI prototype that shares TxVPN's graphite/silver visual identity.

## Current scope
- System, light, and dark appearance modes.
- Subscription policy fields for validity (days), data allowance (GB), and allowed devices.
- Positive-number validation and a request preview.
- No collection or storage of account passwords.

## Not production-ready
This is a UI prototype. It does not create or sign TXcfg files, authenticate provider accounts, meter traffic, or enforce quotas/device limits. Those functions require a deployed TxVPN backend and an authorized provider integration. The server must be the source of truth for shared usage and subscription status.

## Build
The repository Android workflow generates the Android platform project with Flutter and builds this app alongside TxVPN.
