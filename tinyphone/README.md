# Tinyphone

Tinyphone sets up a kid's or a parent's iPhone with a Mac, once, so the phone keeps only the apps you chose and can't undo it. After that, change it from anywhere.

Ask Claude what mode a phone is in, put a phone in Kid, Essentials, Dumbphone or Easy, give a phone another mode for an hour, answer what a phone asked for, or add someone it can call. Every change shows in the phone's History with who made it, and removing a contact always asks you first.

It needs Tinyphone for Mac to set a phone up, and Wireless Changes turned on for changes to reach the phone in seconds; any other phone takes them the next time it is plugged into your Mac. Tinyphone never reads messages, photos or where someone is.

## What the plugin holds

- one MCP server, Tinyphone, at https://mcp.tinyphone.app/mcp over streamable HTTP. Connecting opens Tinyphone's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - tinyphone-cannot-do: What Tinyphone cannot do, so an assistant says so instead of pretending. Use when the person asks Tinyphone to set up a phone from the chat, read messages, photos or where someone is, change a mode's apps, the Home Screen or the rules, erase, lock or find a phone, or pay for Tinyphone on more phones.
  - tinyphone-onboarding: Connect Tinyphone, then show the family's phones, or start setting one up when there are none. Use when the person first connects Tinyphone, asks what it can do, or has no phones in it yet.
  - tinyphone-phones: See and change a family's iPhones with Tinyphone: their modes, apps, requests and contacts. Use when the person asks what mode a phone is in or what it has, wants to put a mode on for good or for a while, answer what a phone asked for, or add or remove someone a phone can call.
  - tinyphone-setup: Walk a person through setting up an iPhone or iPad with Tinyphone for Mac, step by step, then changing it from anywhere. Use when someone wants to set up a phone or an iPad with Tinyphone, asks how setup works, or the family has no phones yet.

## Install

In Claude, add Tinyphone from the directory. In Claude Code:

```
/plugin install tinyphone --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.tinyphone.app/mcp only when you ask for something Tinyphone does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://tinyphone.app/docs/mcp
- Privacy policy: https://tinyphone.app/privacy
- Terms: https://tinyphone.app/terms
- Support: https://tinyphone.app/contact

By system operator (System Operator LLC). MIT license.
