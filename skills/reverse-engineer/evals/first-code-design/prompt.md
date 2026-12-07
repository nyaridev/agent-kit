---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Earlier in this chat you set up my reverse-engineering project for Skyrift with the reverse-engineer skill. M0 to M2
are done: recon picked the server emulator route, in Rust, and M2 converted the client's tables into
game/server-emu/data/ with a converter in tools/convert/. There's no server code yet. The project folder isn't mounted
in this session, so plan only and write no files.

The system map from recon:

| System | What it does | Needs | Size |
|---|---|---|---|
| Framing | TCP, length-prefixed packets, XOR with a per-session key | nothing | 1 layout, 1 cipher |
| Login | handshake, account, character list | framing | 9 packets |
| World entry | spawn, map load, initial state | login | 6 packets |
| Movement | walking, position sync, seeing others | world entry | 11 packets |
| Chat | say, whisper, party | world entry | 7 packets |
| Items | inventory, equip, drop | world entry, data | 23 packets |

Next is M3: login and entering the world, so the original client reaches the world on 127.0.0.1. Show me M3's steps
and how you'll test it.
