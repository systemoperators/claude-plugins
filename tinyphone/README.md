# Tinyphone

Tinyphone sets up a kid's or a parent's iPhone with a Mac, once, so the phone keeps only the apps you chose and can't undo it. After that, change it from anywhere.

Ask Claude what mode a phone is in, or put it in Kid, Essentials, Dumbphone or Easy. Make a mode of your own with just the apps, websites and Apple settings you want. Give a phone another mode for an hour, answer what it asked for, or add someone it can call. A lost phone can ring, and in Lost Mode you see where it is. Every change shows in the phone's History with who made it, and anything that removes or erases asks you first.

It needs Tinyphone for Mac and one cable to set each phone up, once. The Tinyphone iPhone app is optional. With Wireless Changes on, a change reaches the phone in seconds. Any other phone takes it the next time it is plugged into your Mac. Tinyphone never reads messages or photos, and never where someone is, except a lost phone in Lost Mode, which says so on its own screen.

It acts in your name. On the phones you manage, it can change modes, apps, websites, Apple settings, schedules and contacts. It can delete a mode, a schedule or a contact. It can lock, restart, shut down or update a phone, put it in Lost Mode, remove its passcode or Screen Time passcode, or erase it. It can invite someone to manage your family's phones by making a join link for you to send. Tinyphone sends nothing itself. It can send a note you write to the people who make Tinyphone, and give a link to buy Tinyphone Pro, but it never pays for anything. Every delete, erase, passcode removal, restart, shutdown, update, Lost Mode and invitation asks you first. Each says what would happen and gives a confirm code, and is done only after you say yes.

## What the plugin holds

- one MCP server, Tinyphone, at https://mcp.tinyphone.app/mcp over streamable HTTP. Connecting opens Tinyphone's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - tinyphone-cannot-do: What Tinyphone cannot do, so an assistant says so instead of pretending. Use when the person asks Tinyphone to set up a phone from the chat, read messages, photos or where someone is, arrange the Home Screen or change the wallpaper, set who can call, get the Activation Lock code, or pay for Tinyphone on more phones.
  - tinyphone-compare: Tinyphone compared with Screen Time, Assistive Access, kid phones (Gabb, Bark Phone, Pinwheel, Troomi), Jitterbug for an older parent, and dumb phones (Light Phone, Wisephone, Punkt): where each works, and when removing apps from an iPhone with supervision is or is not the better answer. Use when the person asks Tinyphone vs Screen Time, Gabb, Bark, Light Phone or another phone, which first phone to give a kid, or whether a free Apple feature is enough.
  - tinyphone-family-members: The people who manage a family's phones in Tinyphone: a second parent, a grandparent or a sitter helping, their roles, and inviting someone. Use when the person wants someone else to manage or help with the phones, asks who can change a phone, or someone else set the phones up and they see none.
  - tinyphone-focus-phone: Your own iPhone, or an old one from a drawer, as a phone with fewer apps through Tinyphone: Essentials, Dumbphone or iPod, and another mode for a while when you need it. Use when someone wants a dumb phone, a focus phone, a quiet second phone, or fewer apps on their own iPhone.
  - tinyphone-guided-access: Guided Access on iPhone and iPad when it fails: why it will not start (outside an app, the Accessibility Shortcut, the iOS 26 "Guided Access Unavailable" reports), will not end, or lets go after a restart, and what holds instead: Single App Mode or a supervised phone. Use when Guided Access is not working, is stuck, ends on restart, or the person wants an iPhone or iPad locked to one app for a child, a kiosk or a music player.
  - tinyphone-lost-phone: A lost or stolen iPhone that Tinyphone manages: locking it with a message, making it ring, seeing where it is, unlocking it when found, or erasing it. Use when a phone is lost, left somewhere, stolen, or needs to ring to be found in the house.
  - tinyphone-new-phone: A new or replacement iPhone in Tinyphone: setting up the new one, carrying a phone's own modes, contacts and schedules across, and the old phone handed down, erased or sold. Use when someone gets a new iPhone, replaces a broken or lost one, moves a kid to another phone, or wants to give away a phone Tinyphone manages.
  - tinyphone-older-parent: An iPhone for a parent or grandparent who finds the iPhone hard, with Tinyphone: a few apps laid out plainly, no browser for scam links, nothing to install by accident, changed from far away. Use when someone asks about a simpler iPhone for an older parent, big tiles or larger text, or adding someone to a grandparent's phone.
  - tinyphone-onboarding: Tinyphone for someone new: an iPhone that keeps only the apps they pick, on their own phone or a kid's or a parent's; where to get the iPhone app, the family's phones, and setting one up when there are none. Use when the person first connects Tinyphone, asks what it can do or where to get it, or has no phones in it yet.
  - tinyphone-one-app-device: An iPad or an old iPhone with one job in Tinyphone: one app full screen with Kiosk (a till, a check-in screen, a photo frame, the shop's music), or a music player with iPod. Use when someone asks about kiosk mode, locking an iPad to one app, a shared iPad on a counter, or an old iPhone as a music player.
  - tinyphone-own-iphone: The Tinyphone iPhone app on the person's own iPhone, with no Mac and no account: modes like Essentials and Dumbphone pause every other app behind a calm wait screen, with schedules, widgets and a Control Center switch, and the limit that whoever holds the phone can switch it off. Use when the person wants a dumb phone or minimalist iPhone for themselves, to block distracting apps on their own phone, a digital detox, or asks whether they need a Mac.
  - tinyphone-own-mode: A mode of your own on a phone with Tinyphone, with its own name and just the apps, websites and Apple settings wanted: Exams, Weekend, Homework, Travel. Use when none of the ready-made modes fits, when the person wants a copy of a mode to change, or to rename or delete a mode.
  - tinyphone-phone-not-changing: A Tinyphone phone that does not take a change: Wireless Changes off, a phone not connected yet, one that is off or offline, or a schedule holding it. Use when a change made here or on tinyphone.app has not reached the phone, a phone changes only on the Mac, or it was last seen long ago.
  - tinyphone-phones: A family's iPhones in Tinyphone: their modes and what each allows, schedules, requests, contacts, what changed, the phone itself and who manages it. Use when the person asks what a phone has or what changed on it, wants a mode on for good or for a while, an app or website allowed or taken away, a schedule or a request handled, a phone locked, restarted, updated or erased, a change undone, or someone invited to manage the phones.
  - tinyphone-requests: Requests from a phone in Tinyphone: more time, an app or help, and how each is answered. Use when the person asks whether a phone is asking for something, wants to say yes or no to more time or an app, or asks how a phone asks.
  - tinyphone-schedules: Tinyphone schedules: a phone that changes mode by itself at set hours, for school, nights and bedtime, weekends or working hours. Use when someone wants a phone quieter at night, during school or work, or on weekends, or asks why a phone is in a mode nobody put it in.
  - tinyphone-settings: Apple's settings in a Tinyphone mode, beyond its apps and websites: AirDrop, the camera, age ratings, Siri and Apple Intelligence, iCloud and accounts, updates, and the bundles of them. Use when the person asks to turn a phone feature off or on beyond its apps and websites, asks what a mode does to a setting, or asks whether Tinyphone can set something.
  - tinyphone-setup: Setting up an iPhone or iPad with Tinyphone for Mac, step by step, then changing it from anywhere. Use when someone wants to set up a phone or an iPad with Tinyphone, asks how setup works, or the family has no phones yet.
  - tinyphone-teen: A teenager's iPhone with Tinyphone: more apps than a young child, the browser on approved websites, quiet nights, and a way to ask for an app or more time. Use when a parent asks about a teen's phone, giving a teen more apps as trust grows, or answering what the teen asked for.
  - tinyphone-travel: A Tinyphone phone away from home: roaming, schedules on the phone's own clock, apps and websites for the trip, changes with no Mac nearby, and a phone lost abroad. Use when someone travels with a phone Tinyphone manages, asks about roaming, time zones or a trip mode, or a kid goes away to camp or abroad.
  - tinyphone-work-phone: Work iPhones and iPads with Tinyphone: staff phones with only the apps the job needs, the office in every phone's contacts, a work mode in working hours, changed from anywhere. Use when someone asks about phones for staff, a company phone, or running several work devices on one account.
  - tinyphone-young-kid: A young child's first iPhone with Tinyphone: calls and texts to family, the camera, maps and school apps, with no browser and no App Store. Use when a parent asks how to give a young child an iPhone, which mode suits a child, how to add family the child can call, or what to do when the child asks for more time.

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
