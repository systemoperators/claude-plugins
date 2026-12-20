# Vintage

Vintage shows the Claude Code sessions running on your Macs, from Claude on the web or your phone.

Ask what waits for you: the sessions that stopped with a question come first, with the answers they offer, then the ones that finished their turn, longest wait first. Answer one from the chat; Vintage asks you first, then types the answer into the session's own tab.

See what every session is doing, its context size and what a step would cost on the API. Pause a busy session to free the Mac, and resume it later.

See each Claude account's room for the next five hours and the week, which one to use next, and which Mac is calmest.

Your sessions stay on your Mac. The free Vintage app for Mac answers each request; the server passes it along and keeps nothing it says.

## What the plugin holds

- one MCP server, Vintage, at https://mcp.vintage.dev/mcp over streamable HTTP. Connecting opens Vintage's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - vintage-macs: The person's Macs, how busy each is, and which is calmest for a new session. Use when they ask which Mac to use, whether a Mac is overloaded, or what a session is running on.
  - vintage-onboarding: Start with Vintage: pair the person's Mac with the code Vintage shows, then the first things to ask. Use when Vintage's tools say no Mac is paired, when the person gives a code like K7MQ-4PXR, or asks what Vintage can do.
  - vintage-seats: Each Claude account's room for the next five hours and the week, and which to use next. Use when the person asks which account has room, when a limit resets, or which seat to start a new session on.
  - vintage-waiting: The Claude Code sessions that wait for the person, what each asked, and answering one with their yes. Use when they ask what is waiting, what a session asked or said, or tell you how to answer a session.

## Install

In Claude, add Vintage from the directory. In Claude Code:

```
/plugin install vintage --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.vintage.dev/mcp only when you ask for something Vintage does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://vintage.dev/claude
- Privacy policy: https://mcp.vintage.dev/privacy
- Support: https://vintage.dev/support

By system operator (System Operator LLC). MIT license.
