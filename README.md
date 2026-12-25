# AI Player Controls

Experimental client-side NeoForge mod for AI-assisted Minecraft testing. ChatGPT with appropriate PC access can write local commands and read player state through the included Python controller. It needs permission to access the instance folder and run the controller. No AI model or direct ChatGPT integration is bundled. Other AI assistants have not been tested.

## Use

Target Minecraft 1.21.1, NeoForge 21.1.268 and Java 21. Install the JAR in the instance mods folder. Open a world and keep the game focused. Create a localcontrols folder in the instance directory. Set LOCALCONTROLS_DIR to its absolute path and run `python control.py status`.

Commands are read from localcontrols/command.txt and responses appear in state.txt. Write to a temporary file and rename it to avoid partial reads. Only one command runs at a time.

```text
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
```

Durations are ticks, capped at 200. Yaw and pitch are absolute degrees. Flight requires Creative flight permission. Query status again after movement finishes. The tested JAR retains the internal mod ID `localcontrols` and display name Local Controls.

## Source and build

The full buildable source tree is in Local-Controls-source.zip. Extract it before running `gradlew.bat build` with Java 21. The JAR is in build/libs. This is experimental software; use a test world. MIT license.
