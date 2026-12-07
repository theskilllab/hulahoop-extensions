# The desktop shell has no Tauri capabilities, so JS cannot `listen` to Tauri events

project fact

`apps/desktop/src-tauri` has no `capabilities/` dir (`gen/schemas/capabilities.json` is `{}`): only the app's own `invoke` commands work from the webview. To push something from Rust to the page, use `WebviewWindow::eval` dispatching a DOM CustomEvent (like `hulahoop:search`), or add a capability file. The shell is its own Cargo workspace: `just test`/`just lint` do not compile it, only `just shell-check` does (Linux, compile only).
