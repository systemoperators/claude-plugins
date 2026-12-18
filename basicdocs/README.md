# Basic Docs

Basic Docs finds the official form for a task, such as a W-9, a US passport application or a Berlin address registration. It explains every box in the form's own words, with the agency's help quoted from its instructions, and says how to hand the form in, quoted from the agency with its link. It can also fill the form from what you said in the chat: you get a link to the form on basicdocs.app with your answers in place, where you check them, type the numbers that identify you, sign and download the PDF. Your answers travel in the link and are not kept. No account is needed.

## What the plugin holds

- one MCP server, Basic Docs, at https://mcp.basicdocs.app/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - basicdocs-forms: Finds the official form for a task (government agencies in the United States, Germany and the other places Basic Docs covers), explains its boxes with the agency's own help and how to hand it in, and fills it from the chat as a link to the form on basicdocs.app. Use when the person needs a form, asks what a form asks or where it goes, or wants help filling one.

## Install

In Claude, add Basic Docs from the directory. In Claude Code:

```
/plugin install basicdocs --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.basicdocs.app/mcp only when you ask for something Basic Docs does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://basicdocs.app
- Privacy policy: https://basicdocs.app/privacy
- Support: mailto:basicdocs@tinysend.com

By system operator (System Operator LLC). MIT license.
