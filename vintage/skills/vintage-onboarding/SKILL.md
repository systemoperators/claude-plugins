---
name: vintage-onboarding
description: "Start with Vintage: pair the person's Mac with the code Vintage shows, then the first things to ask. Use when Vintage's tools say no Mac is paired, when the person gives a code like K7MQ-4PXR, or asks what Vintage can do."
---

# Start with Vintage

Vintage reads the Claude Code sessions on the person's Macs. Its answers come from their own Mac, through the free Vintage app, so a Mac must be paired once.

- If a tool says no Mac is paired, give the person its three steps as they are. They download Vintage from vintage.dev/download, open it (or run `vintage pair` in Terminal) to see a code, and give you the code. Then wait: calling again before they give the code gets the same answer.
- A code is eight letters and digits, and Vintage shows it with a dash (K7MQ-4PXR). Pass it to pair_mac as the person typed it. A code works once in the next ten minutes. If it does not match, ask them to run `vintage pair` again for a new one.
- After pairing, the Mac connects within seconds. Start with list_waiting_sessions.
- If a tool says the Mac was last connected some time ago, the Mac is asleep or Vintage is closed. Tell the person; nothing was changed.

What people ask first: which sessions wait for them (vintage-waiting), which Claude account has room (vintage-seats), and which Mac is free for a new session (vintage-macs).
