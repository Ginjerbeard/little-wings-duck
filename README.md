# Little Wings Duck (Foundry VTT)

This module adds the duck from the Little wings game to a Foundry VTT world
that uses the **D&D 5e** system. It ships:

- Compendium pack **Little Wings Duck**: the duck as an NPC actor. Drag it to
  the Actors tab or onto a scene.
- Compendium pack **Little Wings Handouts**: the journal with the lore, the stat
  block and the token notes. Drag it to the Journal tab.
- Two optional macros. **Place Little Wings Duck** adds the actor with a ring
  token, puts the token in the middle of the open scene, and adds the handout if
  the world has none. **Little Wings Duck Handout** opens the handout.
- One module setting, **Make the handout when the world loads**. It is off by
  default, so a world load changes nothing unless you turn it on.

## Install from the manifest URL

This page is the copy for people whose network blocks the main site.

1. Open Foundry and go to **Add-on Modules**.
2. Click **Install Module**.
3. Paste this URL in the **Manifest URL** box at the bottom:

   ```
   https://raw.githubusercontent.com/Ginjerbeard/little-wings-duck/main/module.json
   ```

4. Click **Install**. Foundry downloads the zip and unpacks it.
5. Open a world that uses the D&D 5e system and turn the module on in
   **Settings > Manage Modules**.

The module zip is at
`https://raw.githubusercontent.com/Ginjerbeard/little-wings-duck/main/dist/little-wings-duck.zip`.

## Install from the zip file

Use this way when the manifest URL does not work.

1. Open the [Releases page](https://github.com/Ginjerbeard/little-wings-duck/releases)
   and open the release for the version you want.
2. Download `little-wings-duck.zip` from its **Assets** list.
3. Extract the zip into your Foundry `Data/modules` folder. The zip holds the
   module files at its top level, so make the folder name `little-wings-duck`.
   The result must be `Data/modules/little-wings-duck/module.json`.
4. Start Foundry, open a D&D 5e world, and turn the module on in
   **Settings > Manage Modules**.

## Files in this repo

| Path | What it is |
| --- | --- |
| `module.json` | The manifest. Foundry reads this first. |
| `dist/little-wings-duck.zip` | The module files that Foundry downloads. |
| `CHANGELOG.md` | What changed in each version. |
| `LICENSE` | CC BY 4.0. |

The zip comes from the main site:

```
https://little-wings-duck-bl76h3.freebuff.site/releases/1.2.0/little-wings-duck.zip
```

The workflow in `.github/workflows/duck-dist.yml` copies that zip into `dist/`
and attaches it to the release for the current version. Run it from the
**Actions** tab after a new release, or push to it.

## Where to change things

The workflow `.github/workflows/duck-dist.yml` and the script it calls,
`scripts/patch-zip-manifest.py`, live only in the GitHub repo. Change them on
GitHub.

The PNG art files and the site icons are hand-made, with no generator: a change
means new files in the same places.

## Build and release

The actor data lives in `scripts/duck-data.js`. The handout text lives in
`scripts/handout.js`. The pack, the macro and the handout all use those two
files. To change the duck, edit them and run one command:

```sh
bun run release
```

That command:

1. writes `packs-src/duck/duck.json` and `packs-src/handout/handout.json`,
2. builds both packs in `packs/` with the Foundry CLI,
3. builds `little-wings-duck.zip` and the site zip under
   `sites/duck-module/public/releases/<version>/`,
4. copies the site files,
5. runs the checks in `scripts/check-duck-pack.mjs`,
6. checks that the shared parts of this README and the GitHub README match,
   and stops if it cannot read the GitHub copy,
7. starts the workflow that refreshes `dist/little-wings-duck.zip`, or prints
   the page where you can start it,
8. stops if the GitHub mirror zip is still the old build and no workflow was
   started.

Foundry can install from two places: the site URL and the GitHub URL. Both need
the new zip. Deploy the site, then run the workflow **Publish module files** in
the GitHub repo (Actions tab). The command prints the link. If `GITHUB_TOKEN`
is set in the shell, or in the project `.env` file, the command starts the
workflow for you and stops with an error if GitHub refuses the token.

Close Foundry before you build. Foundry locks the packs while a world is open.
After the command, deploy the site with the Sites tool. The packs and the zips
are data, not text. Do not edit them by hand. The PNG art files and the site
icons are hand-made, with no generator: a change means new files in the same
places.

The release zip has the module files at its root, with forward slashes, because
that is what Foundry expects. `little-wings-duck.zip` is wrapped in a folder for
a manual extract.

## Use it at the table

- Drag the duck from the compendium, or run **Place Little Wings Duck**.
- Drag the handout from **Little Wings Handouts** to the Journal tab. Players
  have Observer permission, so they can read it but cannot change it.
- The **Beak** attack rolls from the actor sheet: +4 to hit, 1d4 + 2 piercing.
- Token bar 1 shows hit points. Drag the bar on the token to change them.
- The token is 1 square. The ring shows the duck art on a sky plate. Vision is
  on; turn it off in the token settings if the duck should be blind.
- Each run of the spawn macro makes a new actor. Delete the ones you do not want.

## The stat block

| Field | Value |
| --- | --- |
| Type | Beast, unaligned |
| Armor Class | 12 |
| Hit Points | 5 (1d6 + 2) |
| Speed | 10 ft., fly 40 ft., swim 30 ft. |
| CR | 1/8 |
| Abilities | STR 6, DEX 14, CON 12, INT 4, WIS 12, CHA 10 |
| Senses | Passive Perception 13 |

Actions and traits: **Beak** (+4, 1d4 + 2 piercing, rolls from the sheet),
**Flap**, **Waterproof Down**, **Narrow Gaps**.

## License

CC BY 4.0. See [LICENSE](LICENSE).
