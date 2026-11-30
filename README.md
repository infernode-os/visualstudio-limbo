# visualstudio-limbo

[Limbo](https://infernode.io), the Inferno® shell and mk for
[Visual Studio](https://visualstudio.microsoft.com) 2022 and 2026, from
the InferNode project: the grammars of
[vscode-limbo](https://github.com/infernode-os/vscode-limbo), through
Visual Studio's own TextMate support, and their language configurations.

- **Limbo** (`.b`, or a file beginning `implement Name;`): highlighting
  that follows the native compiler's lexer.
- **The Inferno shell** (sh(1)), for files beginning `#!/dis/sh`.
- **mk** (mk(1)): `mkfile`, `mkconfig`.
- `#` comments toggled with Ctrl+K, Ctrl+C; brackets matched and closed;
  indenting by blocks.

This is the editor's part. Building, running and debugging Limbo in
InferNode's emulator are the VS Code extension's.

## Install

From the Visual Studio Marketplace: Extensions > Manage Extensions,
search for **Limbo**. Or download a `.vsix` (CI keeps one for every
commit, the `limbo-vsix` artifact) and open it.

## Building

On Windows, with Visual Studio's "Visual Studio extension development"
workload:

```
msbuild src\Limbo.csproj -restore -p:Configuration=Release
```

The VSIX holds no code: the grammars in `src/Grammars`, the language
configurations, and `src/languages.pkgdef`, which registers them with
Visual Studio's TextMate support.

## Changing it

The grammars and language configurations are made by `gen.py` from
vscode-limbo's, so the two editors highlight alike; change them there and
run

```bash
python3 gen.py path/to/vscode-limbo
```

`gen.py -c` checks they are up to date (CI runs it).

## Releasing

Actions > Release > Run workflow, with the version: it sets the version
in the manifest, tags `v<version>`, builds and checks the VSIX from the
tag and publishes it to the Visual Studio Marketplace, by
`publishManifest.json` (the item is `InferNode.limbo-visualstudio`; the
VS Code extension is `InferNode.limbo`). The Marketplace lets it in by
trusted publishing: the publisher's policy names `infernode-os`,
`visualstudio-limbo` and `release.yml`, and no token is kept. Run the
workflow with "check" and no version to try it without releasing
anything.

Every night `sync.yml` makes the grammars again from vscode-limbo's main;
when they changed it opens a pull request (`sync/vscode-limbo`) with them
and the pin moved. Merge it and release.

## Notices

Inferno® Operating System, originally by Bell Labs (Lucent), then Vita
Nuova Holdings. InferNode is a fork of it by infernode-os.

Inferno and Limbo are registered trademarks of Vita Nuova Holdings
Limited in the USA and other countries. They are used here only to name
the language these files support. This is not made or endorsed by Vita
Nuova. InferNode™ and its logo are trademarks of Peter Finn.

MIT licensed. See [LICENSE](LICENSE).
