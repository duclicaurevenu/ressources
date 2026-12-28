# Check your consent setup: Law 25, HubSpot, Tag Manager and Consent Mode

A setup checklist, not legal advice.

## The banner

- [ ] It shows for a visitor in Quebec
- [ ] Opt-in type, with a choice by category
- [ ] Accept and Decline carry the same weight, and nothing is checked in advance
- [ ] The text says what you turn on, why, and whether information leaves Quebec
- [ ] Link to the privacy policy
- [ ] A button in the footer lets people change their mind

## The site's code

- [ ] The default denial comes before Tag Manager
- [ ] The default denial isn't limited to European countries
- [ ] No pixel or tag pasted by hand elsewhere in the code
- [ ] No unnecessary name, email or phone number in the dataLayer

## Tag Manager

- [ ] The `consent_choice` trigger exists
- [ ] Page load tags use it, once per page
- [ ] Every statistics tag requires `analytics_storage`
- [ ] Every advertising tag requires `ad_storage`
- [ ] The consent overview shows no forgotten tag

## The tests, each in a private window

| Test | Statistics | Advertising | Date and screenshot |
|---|---|---|---|
| No choice, then a second page | Off | Off | |
| Declines, then submits a form | Off | Off | |
| Accepts everything, then reloads the page | On | On | |
| Accepts statistics only | On | Off | |
| Changes their mind, then reloads the page | Off | Off | |

## What to have a lawyer review

- [ ] Analytics alone, with no ads
- [ ] Consent Mode's advanced mode, if you want to use it
- [ ] Conversions sent from the server after a "no"
- [ ] The assessment for suppliers outside Quebec
