# DarkAio RiftAce player releases

Keep this repository private. Publish only when requested. Verify the owner and visibility before pushing to a2ngell/DarkAio-RiftAce. Keep Pages off. Never import the source repository, its history, SDK, logs, local paths, credentials or diagnostic plugins.

## Quick updates

Use Actions → Player releases → Run workflow on main. Select the champion or plugin and the change type. Write one concrete player-facing change in English. For a champion you can also adjust status and completion. Leave both fields unchanged for Awareness and General. The form updates the latest release, its catalog and the champion pages. Keep previous release entries intact.

Use Added, Updated, Fixed or Known issue. Describe the effect a player can observe. Do not paste raw commits, internal tasks, speculative claims or technical maintenance details. Keep old fixes and known issues in their original versions. Mark later resolutions with a new Fixed entry.

## Champion status

Completion counts the ten recorded milestones of the current champion update at ten points each. These are inventory, comparison, feature review, plan, approval, implementation, independent review, regression checks, release verification and in-game verification. Use the confirmed count from the local project. Completion can reset when a new update begins. Playability is separate. Keep unreviewed champions at Not recommended, explicitly unavailable ones at Not playable, and offline-only candidates at Preview. Ready requires 100% and in-game evidence. Keep Katarina marked Not playable until the maintainer explicitly clears it.

## Publishing a new build

Start from a clean main branch and run git pull --ff-only. The only source for public-facing copy is catalog.json. Update it with the helper or the form. Do not manually edit generated Markdown. For a new champion add the display name, status, both images and the workflow choice.

    python -B .github/update.py --source "VERIFIED_CHECKOUT" --note Ezreal "Fixed" "Replace with a confirmed change that players will notice."

Use one --note per change. Supply a note for each updated plugin. The helper reads only verified local outputs and retains the previous binary for an unchanged version. Update the relevant champion status when the recorded milestones change. Never replace a published binary under the same version.

    python -B .github/render.py
    git add catalog.json builds/darkaio.rplug builds/darkaio.awareness.rplug README.md CHANGELOG.md Awareness.md champions SHA256SUMS
    git diff --cached --check
    git diff --cached --stat

Review the exact staged files and release notes. Use an English commit message summarizing the player impact. For an authorized release push to origin main. Confirm the Player releases workflow succeeded and compare the two downloaded plugins with SHA256SUMS.
