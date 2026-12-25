# Local Controls

Client-only NeoForge 1.21.1 mod for local Minecraft testing. Java 21 and NeoForge 21.1.268 are the build targets.

## Use

Install the JAR in the instance's `mods` folder. Create a `localcontrols` folder in the instance game directory. Open a world and keep the game focused. Commands are read from `localcontrols/command.txt`; results appear in `localcontrols/state.txt`. Write the command to a temporary file and rename it to avoid partial reads. Only one command can run at a time. Commands pause while menus are open or the game is unfocused.

Examples (one command per file):

    status
    look 90 0
    forward 40
    back 20
    left 20
    right 20
    jump 5
    fly true
    up 20
    down 20
    use 20
    attack 20
    stop

Durations are game ticks, clamped to 2–200. Yaw and pitch are absolute degrees. Flight requires permission to fly, typically Creative mode. A new command releases the previous movement. The response is an immediate snapshot, so query status again after movement finishes. The mod does not include an AI or connect to a chat service.

With Python 3, set `LOCALCONTROLS_DIR` to the absolute path of the instance's localcontrols folder, then run `python control.py status` or `python control.py forward 40`. The script waits for acknowledgement.

## Build

Run `gradlew.bat build` on Windows or `./gradlew build` on Linux/macOS. The JAR is in `build/libs`. This is an experimental client mod; use a test world and check compatibility with your modpack.
