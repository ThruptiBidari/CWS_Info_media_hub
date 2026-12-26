**
# Fact Lookup Search Examples

## 1. Approved Document Search

Query:
Wild Seve

Expected Result:
Wild Seve is a CWS initiative supporting communities affected by human-wildlife conflict.

Source:
CWS Wild Seve information

## 2. Case-Insensitive Search

Query:
WILD SEVE

Expected Result:
The system should return the same approved information.

## 3. Unknown Search

Query:
Unknown topic

Expected Result:
No approved information found.

Source:
None

## 4. Unapproved Documents

Expected Result:
The system must not return information from unapproved documents.

## 5. Source Verification

Expected Result:
Every returned fact must include its approved source.

## Approval Rule

Only approved documents can be used as sources for fact lookup.

Unapproved or unsupported information must never be presented as verified facts.
**
