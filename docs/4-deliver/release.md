# How we release

**Not built yet.** Written down now so the first release follows the same path as the samples.

A person publishes a GitHub release. CI builds the plugin from `plugin/` exactly as it is, and attaches the zip to the release. The zip must run on its own, with nothing installed beyond the product's own requirements.

**Before every release:** install the zip in the Claude app and run one real request through it. CI can't check the app.

Until the build script exists, a release is a tag and a zip made by hand.
