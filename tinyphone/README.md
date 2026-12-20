# Tinyphone

Tinyphone sets up a kid's or a parent's iPhone with a Mac, once, so the phone keeps only the apps you chose and can't undo it. After that, change it from anywhere.

Ask Claude what mode a phone is in, put a phone in Kid, Essentials, Dumbphone or Easy, or make a mode of your own with just the apps, websites and Apple settings you want. Give a phone another mode for an hour, answer what a phone asked for, add someone it can call, or make a lost phone ring and see where it is in Lost Mode. Every change shows in the phone's History with who made it, and anything that removes or erases asks you first.

It needs Tinyphone for Mac to set a phone up, and Wireless Changes turned on for changes to reach the phone in seconds; any other phone takes them the next time it is plugged into your Mac. Tinyphone never reads messages or photos, and never where someone is, except a lost phone in Lost Mode, which says so on its own screen.

## What the plugin holds

- one MCP server, Tinyphone, at https://mcp.tinyphone.app/mcp over streamable HTTP. Connecting opens Tinyphone's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - tinyphone-cannot-do: What Tinyphone cannot do, so an assistant says so instead of pretending. Use when the person asks Tinyphone to set up a phone from the chat, read messages, photos or where someone is, arrange the Home Screen or change the wallpaper, set who can call, get the Activation Lock code, or pay for Tinyphone on more phones.
  - tinyphone-compare: Compares Tinyphone with Screen Time, Assistive Access, kid phones (Gabb, Bark Phone, Pinwheel, Troomi), Jitterbug for an older parent, and dumb phones (Light Phone, Wisephone, Punkt): where each works, and when removing apps from an iPhone with supervision is or is not the better answer. Use when the person asks Tinyphone vs Screen Time, Gabb, Bark, Light Phone or another phone, which first phone to give a kid, or whether a free Apple feature is enough.
  - tinyphone-focus-phone: Turn your own iPhone, or an old one from a drawer, into a phone with fewer apps with Tinyphone: Essentials, Dumbphone or iPod, and another mode for a while when you need it. Use when someone wants a dumb phone, a focus phone, a quiet second phone, or fewer apps on their own iPhone.
  - tinyphone-guided-access: Troubleshoots Guided Access on iPhone and iPad: why it will not start (outside an app, the Accessibility Shortcut, the iOS 26 "Guided Access Unavailable" reports), will not end, or lets go after a restart, and what holds instead: Single App Mode or a supervised phone. Use when Guided Access is not working, is stuck, ends on restart, or the person wants an iPhone or iPad locked to one app for a child, a kiosk or a music player.
  - tinyphone-lost-phone: Find a lost or stolen iPhone that Tinyphone manages: lock it with a message, make it ring, see where it is, unlock it when found, or erase it. Use when a phone is lost, left somewhere, stolen, or needs to ring to be found in the house.
  - tinyphone-older-parent: Set up an iPhone for a parent or grandparent who finds the iPhone hard, with Tinyphone: a few apps laid out plainly, no browser for scam links, nothing to install by accident, changed from far away. Use when someone asks about a simpler iPhone for an older parent, big tiles or larger text, or adding someone to a grandparent's phone.
  - tinyphone-onboarding: Starts a person on Tinyphone: what it does (an iPhone that keeps only the apps they pick, on their own phone or a kid's or a parent's), where to get the iPhone app, then connects and shows the family's phones, or starts setting one up when there are none. Use when the person first connects Tinyphone, asks what it can do or where to get it, or has no phones in it yet.
  - tinyphone-one-app-device: Give an iPad or an old iPhone one job with Tinyphone: one app full screen with Kiosk (a till, a check-in screen, a photo frame, the shop's music), or a music player with iPod. Use when someone asks about kiosk mode, locking an iPad to one app, a shared iPad on a counter, or an old iPhone as a music player.
  - tinyphone-own-iphone: Explains the Tinyphone iPhone app on the person's own iPhone, with no Mac and no account: modes like Essentials and Dumbphone pause every other app behind a calm wait screen with Apple's Screen Time, schedules, widgets, Lines and a Control Center switch, and the honest limit that whoever holds the phone can switch it off. Use when the person wants a dumb phone or minimalist iPhone for themselves, to block distracting apps on their own phone, a digital detox, or asks whether they need a Mac.
  - tinyphone-own-mode: Make a mode of your own on a phone with Tinyphone, with its own name and just the apps, websites and Apple settings wanted: Exams, Weekend, Homework, Travel. Use when none of the ready-made modes fits, when the person wants a copy of a mode to change, or to rename or delete a mode.
  - tinyphone-phones: See and change a family's iPhones with Tinyphone: their modes, modes of their own, what each mode allows (apps, websites, the App Store, notifications, links, and any of Apple's settings), schedules, requests, contacts, changes, the phone itself and the family. Use when the person asks what a phone has or what changed on it, wants a mode on for good or for a while, a mode of their own, an app or website allowed or taken away, a schedule made or changed, a request answered, a phone locked, restarted, turned off, updated or erased, a change undone, or someone invited to manage the phones.
  - tinyphone-schedules: Make a phone change mode by itself at set hours with Tinyphone schedules: school hours, nights and bedtime, weekends, working hours. Use when someone wants a phone quieter at night, during school or work, or on weekends, or asks why a phone is in a mode nobody put it in.
  - tinyphone-settings: Find and change any of Apple's settings in a Tinyphone mode: AirDrop, the camera, age ratings for apps, films and books, Siri, Apple Intelligence, iCloud, accounts, the passcode, Bluetooth and Wi-Fi, updates, and the bundles of them. Use when the person asks to turn a phone feature off or on beyond its apps and websites, asks what a mode does to a setting, or asks whether Tinyphone can set something.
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
