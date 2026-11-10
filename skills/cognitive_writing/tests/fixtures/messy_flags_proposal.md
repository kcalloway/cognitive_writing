# Feature flags proposal

## Background stuff
Right now feature flags live in YAML files in each service repo. Changing a flag means a PR and a deploy, which takes about 40 minutes. Last month we needed to turn off the new search ranking during an incident and it took 40 minutes, during which search errors were at 8%.

## Other ideas
We looked at building our own flag service on top of Redis. That would take an estimated 6 engineer-weeks and we'd have to run it. We also looked at keeping YAML but adding hot-reload. That doesn't help for services that cache config at startup, which is 5 of our 12 services.

## Notes
LaunchDarkly costs about $30k/year at our seat count. It adds an external dependency, but the SDKs cache flags locally, so if LaunchDarkly is down, services use the last-known values. Some engineers worry about vendor lock-in.

## What we're thinking
We think we should go with LaunchDarkly. Status is proposed.
