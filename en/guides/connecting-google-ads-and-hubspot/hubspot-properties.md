# The properties to create in HubSpot

They are all contact properties, single-line text. Keep the exact internal names: the code uses them.

## Last campaign, in the form as hidden fields

| Internal name | What it keeps |
| --- | --- |
| `last_utm_source` | The platform, for example google |
| `last_utm_medium` | The type of traffic, for example cpc |
| `last_utm_campaign` | The campaign name |
| `last_gclid` | Google's click ID |
| `last_fbclid` | Meta's click ID |

## First campaign, never in the form

| Internal name | Copied from |
| --- | --- |
| `first_utm_source` | `last_utm_source` |
| `first_utm_medium` | `last_utm_medium` |
| `first_utm_campaign` | `last_utm_campaign` |

## The workflow (Professional or Enterprise)

1. It starts on every form submission, with re-enrollment turned on.
2. If `first_utm_source` is empty, it copies the three values.
3. Otherwise, it does nothing.
