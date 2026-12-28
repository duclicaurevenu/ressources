# The pipeline template

It goes with the guide [Set up your CRM from lead to deal](https://duclicaurevenu.com/en/guides/setting-up-your-crm-from-lead-to-deal). Copy only the pipelines you need, then change the names to yours.

The same table is available for Excel and Google Sheets: [stages.csv](stages.csv).

## Which pipelines to take

| You sell | Take |
| --- | --- |
| Projects | Leads, deals for project sales, projects |
| Recurring services | Leads, deals for recurring sales, renewals |
| Both | All five, with one deal for each part |

A stage stays only if two people would pick the same one. “Follow-up”, “hot” and “on hold” aren’t stages.

## Lead pipeline

| Stage | What lets a record in | Who moves it | Maximum age | Your name for it |
| --- | --- | --- | --- | --- |
| New | The lead is created and assigned to one person. | Marketing |  |  |
| Attempting | A first call or email went out. | Sales |  |  |
| Connected | The person replied. | Sales |  |  |
| Qualified | The need is confirmed in conversation. The contact becomes an SQL. | Sales |  |  |
| Disqualified | A reason is picked from the list. | Sales |  |  |

## Deal pipeline, project sales

| Stage | What lets a record in | Who moves it | Maximum age | Your name for it |
| --- | --- | --- | --- | --- |
| Need scoped | The scope, an amount and a plausible date are noted. | Sales |  |  |
| Quote sent | The document went out. | Sales |  |  |
| Quote presented | The meeting with the decision maker took place. | Sales |  |  |
| Verbal agreement | The decision maker said yes. | Sales |  |  |
| Won | The contract is signed. | Sales |  |  |
| Lost | A reason, and a follow-up date. | Sales |  |  |

## Project pipeline

| Stage | What lets a record in | Who moves it | Maximum age | Your name for it |
| --- | --- | --- | --- | --- |
| Kickoff | The kickoff meeting took place. | Delivery |  |  |
| In production | The work has started. | Delivery |  |  |
| Delivered | The client accepted the work. A follow-up date is set. | Delivery |  |  |

## Deal pipeline, recurring sales

| Stage | What lets a record in | Who moves it | Maximum age | Your name for it |
| --- | --- | --- | --- | --- |
| Discovery done | The problem, an amount and a plausible date are noted. | Sales |  |  |
| Demo done | The demo took place with the decision maker. | Sales |  |  |
| Proposal sent | The price and the term went out. | Sales |  |  |
| Verbal agreement | The decision maker said yes. | Sales |  |  |
| Won | The subscription is signed. | Sales |  |  |
| Lost | A reason, and a follow-up date. | Sales |  |  |

## Renewal pipeline

| Stage | What lets a record in | Who moves it | Maximum age | Your name for it |
| --- | --- | --- | --- | --- |
| To renew | The end date is 90 days away, or whatever you choose. | You decide |  |  |
| Offer sent | The client has the new terms. | You decide |  |  |
| Renewed | The new agreement is signed. | You decide |  |  |
| Not renewed | A reason is picked. | You decide |  |  |

## The handoff from marketing to sales

- Who takes the lead: [a name]
- How fast: [a number of hours]
- What makes it qualified: [two or three criteria, the same for everyone]

## The lifecycle stages

The CRM updates them on its own. The team doesn't change them by hand.

| Stage | What it means |
| --- | --- |
| Subscriber | The person gave their email, with no intent to buy |
| Lead | They raised their hand |
| MQL | They look like your ideal customer and show interest |
| SQL | Sales talked to them and confirmed a real need |
| Opportunity | A deal is open, with an amount and a plausible date |
| Customer | The deal is won |

## Lost reasons

Required at closing, eight at most: no budget, already has a provider, bad timing, wrong person, outside our offer, price, competitor, no response.

## The fields to create

| Record | Fields |
| --- | --- |
| Contact | Original source, owner, role |
| Company | Industry, size, your ideal customer criteria |
| Lead | Source, create date, disqualification reason |
| Deal | Amount, close date, source, original lead date, lost reason |
| Deal, project sales | Delivery date, follow-up date |
| Deal, recurring sales | End date, contract length, deal type |

[Back to the guide’s files](README.md)
