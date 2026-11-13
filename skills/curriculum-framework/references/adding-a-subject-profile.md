# Adding a subject profile (for example, English)

The framework is one document with one profile per subject. The object model, tests, link types and gates stay the same; a profile supplies what is subject-specific.

A profile needs:

1. **Domain list** with codes, taken from the subject's framework document (for English, the Version 4 document in Drive), confirmed with the user.
2. **Source of outcomes** and how to read it (for SLOF, the subject rows of each grade tab).
3. **Knowledge item kinds**: confirm that the four kinds and the two questions apply. If two authors cannot agree on kinds for the subject, report it before building; the gate depends on the kind.
4. **Typical conditions** for the subject (text length, genre, response mode).
5. **Three worked skill records and three knowledge items** checked by the user before any stage runs.

Write the profile as `references/<subject>-profile.md` in this skill and set `meta.profile` in the data file. Until a profile exists, tell the user the subject is not ready and offer to draft the profile with them.
