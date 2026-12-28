# The prompts from the guide

Replace what’s in brackets, and keep the order: each prompt builds on the one before. The access to give before each one is in the guide on [duclicaurevenu.com](https://duclicaurevenu.com/en/guides/setting-up-tag-manager-and-analytics-with-claude-code).

## Take the inventory

```text
Take an inventory of my Tag Manager container [GTM-XXXXXXX] and my Analytics property [name or number]. For Tag Manager, write a Python script with google-api-python-client and this folder’s .venv environment. Load the access with Credentials.from_authorized_user_file, from ~/.config/google-tracking/tag-manager.json, without ever displaying what’s in that file. Read the live version and the workspaces. Respect the limit of 25 requests per 100 seconds. For Analytics, use the analytics-mcp connector. Also look at my site’s code [address or folder] to find tags placed directly in it. Don’t change anything. Write the result to inventory.md: each tag with its trigger and destination, possible duplicates, paused tags, items that are never used, key events and custom dimensions. Separate what you read from what you’re assuming.
```

## Ask for a proposal

```text
Read tracking-plan.md and inventory.md. Prepare the Tag Manager setup that’s missing, without creating anything yet. Show me a table: name, type, trigger, variables, parameters and destination. Reuse what already exists. For Analytics tags, copy the structure of the tag [name of the model tag]. Follow this naming: “GA4 - generate_lead” for a tag, “Event - generate_lead” for a trigger, “DL - form_id” for a variable. No custom HTML tags. Tell me what isn’t clear in the plan, then wait for my approval.
```

## Create in a workspace

```text
Approved. Create a new workspace named [Tracking - date] and work only in that one. Create the variables, then the triggers, then the tags. If an item with the same name exists, stop. Don’t delete anything, and don’t change anything that was there before. At the end, read the workspace back through the API and compare it with the approved proposal. Give me the list of changes, any differences and the link to the workspace. Don’t create a version and don’t publish.
```

## Apply the plan in Analytics

```text
In the Analytics property [name or number], compare the key events and custom dimensions with tracking-plan.md. Show me what’s missing and wait for my approval. Then create only what I approved, with the analytics-mcp connector. Don’t change or archive anything else. At the end, read the property back and confirm what was created.
```
