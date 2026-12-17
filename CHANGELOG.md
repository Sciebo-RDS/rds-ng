# RDS-NG - Changelog

## v1.9.0 - 2026-12-17

### New

- Support for tenant-specific metadata profiles

### Improvements

- Make connection timeouts adhere to the timeout value set in `values.yaml` for k8s deployments

## v1.8.0 - 2026-12-03

### Improvements

- Connector settings can be overridden on a per-tenant basis
- Extended the Dataverse connector
- Increased some networking timeouts

## v1.7.1 - 2026-11-11

### Fixes

- Fix Zenodo uploads

## v1.7.0 - 2026-10-27

### Improvements

- The Nextcloud integration app now uses Vue instead of jQuery

## v1.6.0 - 2026-09-30

### New

- Network timeout can be set in the charts
- Extra environment variables can be set in the charts
- Made the charts more flexible (thanks to Lars Delhage)

### Improvements

- Updated various metadata fields
- Minor UI improvements

### Fixes

- Do not show disabled connectors in the _Upload Project_ form
- Enforce unique connection names
- Properly format date values in metadata forms
- Fixed passing the resource type for InvenioRDM
- datasafe-specific fixes

## v1.5.1 - 2026-09-07

### New

- A new advanced local deployment has been added for easier development

### Improvements

- Made the Nextcloud integration app compatible with NC 34
- Scope vendor libraries in the Nextcloud integration app to prevent clashes

### Fixes

- The memory storage driver didn't work properly

## v1.5.0 - 2026-04-20

### New

- Deprovisioning of users (i.e., when the user is deleted in the host system)

### Improvements

- Dialog layout improvements

## v1.4.0 - 2026-03-31

### New

- Connectors can be excluded on a per-tenant basis
- **datastore** connector

### Improvements

- Extended tenant (host+frontend) support
- Reworked Helm charts
- API protocol versions are now compared, leading to notifications in case of mismatches

### Fixes

- Occasional UI freezes on load
- Remove default integration scheme to prevent unattended logins

## v1.3.0 - 2025-12-09

### New

- **datasafe** connector
- **Dataverse** connector
- Authorization strategy `bearer`

### Improvements

- Made connection and transfer attempts use exponential delays to make them more error tolerant
- Append the instance ID to user IDs to avoid clashes between instances

### Fixes

- Optional metadata profiles were always checked for required fields, even if not selected
- Update Python WebDAV library due to issues with file downloads

## v1.2.0 - 2025-10-17

### New

- Support for multiple hosts
- Basic authentication (username/password) support for connectors
- More debugging capabilities

### Improvements

- Unaccessible resource paths are handled less pungent
- Meta and connector information can be set via environment variables
- Configurable support email address

### Fixes

- Project state renewals could lead to deadlocks
- Minor fixes here and there

## v1.1.1 - 2025-08-25

### Improvements

- Connectors log the announcements they send

### Fixes

- User settings could go out-of-sync if the server was unable to apply the new settings

## v1.1.0 - 2025-08-22

### New

- Multiple, user-selectable metadata profiles are now supported where applicable
- Authorization is done through a new endpoint in the integration app to better support multiple frontends on a single backend

### Improvements

- When adding a new connection, the authorization process will start automatically
- Retry authorization requests a few times before failing
- The usual bit of small UI improvements

## v1.0.4 - 2025-07-25

### Improvements

- Show a hint if no connections have been added in the projects list

### Fixes

- The wrong root directory is used for data annotation

## v1.0.3 - 2025-07-22

### Improvements

- Load file trees dynamically to avoid performance issues

### Fixes

- Authorization site doesn't display correctly on smaller resolutions
- Minor UI fixes

## v1.0.2 - 2025-07-14

### Improvements

- More helpful error pages
- Other small UI improvements

### Fixes

- Auto-reload doesn't work in Firefox

## v1.0.1 - 2025-07-10

### Fixes

- Minor UI fixes

## v1.0.0 - 2025-07-03

First public beta release, now under the product name **bridgit**.

## v0.7.0 - 2024-10-07

First minimal viable product release

## v0.0.0 - 2023-05-04

Project kickoff
