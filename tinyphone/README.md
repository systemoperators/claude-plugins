# Tinyphone

Tinyphone sets up a kid's or a parent's iPhone with a Mac, once, so the phone keeps only the apps you chose and can't undo it. After that, change it from anywhere.

Ask Claude what mode a phone is in, put a phone in Kid, Essentials, Dumbphone or Easy, give a phone another mode for an hour, answer what a phone asked for, or add someone it can call. Every change shows in the phone's History with who made it, and removing a contact always asks you first.

It needs Tinyphone for Mac to set a phone up, and Wireless Changes turned on for changes to reach the phone in seconds; any other phone takes them the next time it is plugged into your Mac. Tinyphone never reads messages, photos or where someone is.

## What the plugin holds

- one MCP server, Tinyphone, at https://mcp.tinyphone.app/mcp over streamable HTTP. Connecting opens Tinyphone's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - tinyphone-cannot-do: What Tinyphone cannot do, so an assistant says so instead of pretending. Use when the person asks Tinyphone to set up a phone from the chat, read messages, photos or where someone is, arrange the Home Screen or change the wallpaper, set who can call, erase or find a phone, or pay for Tinyphone on more phones.
  - tinyphone-focus-phone: Turn your own iPhone, or an old one from a drawer, into a phone with fewer apps with Tinyphone: Essentials, Dumbphone or iPod, and another mode for a while when you need it. Use when someone wants a dumb phone, a focus phone, a quiet second phone, or fewer apps on their own iPhone.
  - tinyphone-older-parent: Set up an iPhone for a parent or grandparent who finds the iPhone hard, with Tinyphone: a few apps laid out plainly, no browser for scam links, nothing to install by accident, changed from far away. Use when someone asks about a simpler iPhone for an older parent, big tiles or larger text, or adding someone to a grandparent's phone.
  - tinyphone-onboarding: Connect Tinyphone, then show the family's phones, or start setting one up when there are none. Use when the person first connects Tinyphone, asks what it can do, or has no phones in it yet.
  - tinyphone-one-app-device: Give an iPad or an old iPhone one job with Tinyphone: one app full screen with Kiosk (a till, a check-in screen, a photo frame, the shop's music), or a music player with iPod. Use when someone asks about kiosk mode, locking an iPad to one app, a shared iPad on a counter, or an old iPhone as a music player.
  - tinyphone-phones: See and change a family's iPhones with Tinyphone: their modes, what each mode allows (apps, websites, the App Store, notifications, links), schedules, requests, contacts, changes and the family. Use when the person asks what a phone has or what changed on it, wants a mode on for good or for a while, an app or website allowed or taken away, a schedule made or changed, a request answered, a phone locked, restarted or updated, a change undone, or someone invited to manage the phones.
  - tinyphone-schedules: Make a phone change mode by itself at set hours with Tinyphone schedules: school hours, nights and bedtime, weekends, working hours. Use when someone wants a phone quieter at night, during school or work, or on weekends, or asks why a phone is in a mode nobody put it in.
  - tinyphone-setup: Walk a person through setting up an iPhone or iPad with Tinyphone for Mac, step by step, then changing it from anywhere. Use when someone wants to set up a phone or an iPad with Tinyphone, asks how setup works, or the family has no phones yet.
  - tinyphone-teen: Set up a teenager's iPhone with Tinyphone: more apps than a young child, the browser on approved websites, quiet nights, and a way to ask for an app or more time. Use when a parent asks about a teen's phone, giving a teen more apps as trust grows, or answering what the teen asked for.
  - tinyphone-work-phone: Set up work iPhones and iPads with Tinyphone: staff phones with only the apps the job needs, the office in every phone's contacts, a work mode in working hours, changed from anywhere. Use when someone asks about phones for staff, a company phone, or running several work devices on one account.
  - tinyphone-young-kid: Set up and run a young child's first iPhone with Tinyphone: calls and texts to family, the camera, maps and school apps, with no browser and no App Store. Use when a parent asks how to give a young child an iPhone, which mode suits a child, how to add family the child can call, or what to do when the child asks for more time.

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
