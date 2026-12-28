# Tracking plan

## generate_lead
- When: the contact form is sent and accepted
- Signal from the site: dataLayer.push({event: "generate_lead", form_id: "contact"})
- Parameter: form_id (which form)
- Destination: Analytics
- Key event: yes, counted once per event
- Never in the event: name, email, phone

## [event_name]
- When: [what has to have really happened]
- Signal from the site: dataLayer.push({event: "[event_name]", [parameter]: "[value]"})
- Parameter: [parameter] ([what it's for])
- Destination: [Analytics]
- Key event: [yes or no], [counted once per event or once per session]
- Never in the event: name, email, phone
