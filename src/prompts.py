def build_event_context(

    school,

    region,

    event_title,

    event_type,

    date,

    time,

    venue,

    address,

    rsvp_link,

    tone,

    details,

):

    return f"""

School: {school}

Region: {region}

Event Title: {event_title}

Event Type: {event_type}

Date: {date}

Time: {time}

Venue: {venue}

Address: {address}

RSVP Link: {rsvp_link}

Tone: {tone}

Details: {details}

"""

def build_newsletter_prompt(event_context, tone):

    return f"""

Write a polished alumni newsletter section for this event.

Tone: {tone}

Include:

- a title

- event logistics

- community-focused language

- RSVP encouragement

Event details:

{event_context}

"""

def build_instagram_prompt(event_context, tone):

    return f"""

Write an Instagram caption for this alumni event.

Tone: {tone}

Include:

- emojis

- a call to action

- hashtags

- concise social copy

Event details:

{event_context}

"""

def build_story_prompt(event_context, tone):

    return f"""

Create 3 Instagram Story slides for this alumni event.

Tone: {tone}

Make them:

- short

- punchy

- visually engaging

Event details:

{event_context}

"""

def build_full_newsletter_prompt(events, school, region, tone):

    return f"""

Write a complete alumni club newsletter using the saved events below.

School: {school}

Region: {region}

Tone: {tone}

Requirements:

- Start with a short community-focused intro

- Include each event as its own section

- Include date, time, venue, address, and RSVP link when available

- Make the newsletter feel cohesive, not like separate unrelated blurbs

- End with a warm call to action

- Do not include Instagram content

- Do not include volunteer checklist content

Saved events:

{events}

"""