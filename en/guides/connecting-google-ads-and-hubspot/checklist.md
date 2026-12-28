# Test the whole chain, from the ad to the CRM

Run it again after every change to the site.

- [ ] The parameters stay in the address once the page has loaded
- [ ] Nothing fires when I decline cookies
- [ ] The `hubspot_form_submit` event appears only once in Tag Manager's preview mode
- [ ] The contact exists in HubSpot, with the right source
- [ ] The hidden fields are filled in, and the first campaign doesn't change on the second submission
- [ ] I move a test contact to the qualified stage, and HubSpot sends the event
- [ ] A real lead from an ad appears in Google Ads after its stage changes
- [ ] The same journey works on a phone
