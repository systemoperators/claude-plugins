---
name: folder-cloudflare
description: "Explains keeping Folder folders in the person's own Cloudflare R2 buckets: what R2 is, connecting buckets so each shows as a folder in Finder, the Files app and folder.dev, the small folder-* workers Folder adds, who bills the storage, and removing Folder from the account. Use when the person asks about Cloudflare R2, using their own R2 or S3-compatible bucket as a folder on a Mac, where their files are stored, or what their own storage costs."
---

# Folders in their own Cloudflare

Most people keep their folder on Folder, which needs no Cloudflare account. A folder can instead live in the person's own Cloudflare R2 buckets, where the storage is theirs and we are never in the data path.

## What R2 is

Cloudflare R2 is object storage: buckets in their Cloudflare account that hold files. It speaks the S3 API, so tools built for Amazon S3 work with it. Reading files out of R2 has no egress fees, and there is a free tier every month. On its own, R2 has no folder in Finder, no history of a file (an overwrite or a delete is final) and no share link with a password; Folder adds those.

## Connect

They sign in with Apple, then connect Cloudflare: In Your Cloudflare on Folder for Mac's first screen, or Connect Cloudflare in the web's folder list. They pick the buckets, or make one on the same page, and each shows up as a folder in Finder, the Files app and on folder.dev.

## What Folder puts in their account

A few small workers named `folder-*` and tagged, so they can see them in the Cloudflare dashboard. They give the buckets versions, share links and invites.

- Settings › Your Cloudflare › Usage, Costs and Updates on folder.dev shows what their folders keep there, old versions included.
- Remove Folder From This Account, on the same page, deletes the workers. The buckets stay with every file, and the older versions stay in each bucket's `.dev` folder.

## What they get on top of R2

- every overwrite and delete kept and restorable
- share links with a password or an end date
- invites that put the folder in someone else's Finder, with no Cloudflare login for them

## Who pays

Cloudflare bills them directly at R2's price; we never see the bill. A folder in their own Cloudflare needs no Folder Pro and has no space limit. Never quote Cloudflare's prices: Cloudflare's own R2 pricing page has them.

This connection reads and writes a folder in their Cloudflare like any other, once they tick it when they connect. list_folders says where each folder lives.
