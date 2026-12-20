# Cepheid — Information Classification & Access Architecture

## Classification tiers

1. **Open (public)** — research objectives, questions, motivations, established
   findings, published frameworks, general methodology, approved-for-release
   material.
2. **Restricted (controlled access)** — preliminary/unvalidated findings,
   unpublished discoveries, detailed experimental results, emerging
   architectures, strategically significant hypotheses, IP-relevant discussion.
3. **Private/Protected (highly confidential)** — proprietary algorithms,
   protocols and implementation details, unpublished technical breakthroughs,
   vulnerability/exploit details, internal strategic assessments, sensitive raw
   data and credentials.

## Why folder-level access control was rejected

GitHub (and Git generally) has no native per-folder read/write ACL within a
single repository: every collaborator with repo access sees every folder,
including full history. A folder naming convention (`public/`, `restricted/`,
`private/`) inside one repo is not an access control — it is a label. Enforcing
the three tiers above therefore requires tier boundaries at the **repository**
level, where GitHub's actual permission system (private/public, collaborators,
branch protection) applies.

## Chosen architecture

Three repositories, one per tier:

| Tier | Repo | Visibility |
|---|---|---|
| Open | [`cepheid-public`](https://github.com/Brian-otieno592/cepheid-public) | Public |
| Restricted | `cepheid-restricted` | Private — named collaborators only |
| Private/Protected | `cepheid-private` | Private — minimal access, no outside collaborators |

`cepheid-public`, `cepheid-restricted` and `cepheid-private` have been created.
The intended end state is for this folder (`research/cepheid/` in
`secure-computing`) to carry `cepheid-restricted` and `cepheid-private` as git
submodules at `restricted/` and `private/`, so the tree still reads as
`research/cepheid/{public,restricted,private}` while each folder's actual
content and access are governed by its own repo. A submodule link only exposes
a commit pointer in the parent (public) repo — not the private content itself.

**Status: blocked.** The GitHub PAT used for this setup is a fine-grained token
scoped only to `secure-computing`; it can read and write here, but cannot write
to the three new repos (confirmed via a probe write — 403, "Resource not
accessible by personal access token"). Day 1 content is staged here instead
since it is Open-tier and this repo is public. To unblock: in GitHub → Settings
→ Developer settings → Personal access tokens → Fine-grained tokens, edit the
token's **Repository access** to include `cepheid-public`, `cepheid-restricted`
and `cepheid-private` (or switch it to "All repositories"), then re-run the
migration: push the already-written `cepheid-public` content (Day 1 doc +
README) and wire the two private repos in as submodules here.

## Immediate recommendation independent of the above

**Revoke and regenerate the PAT shared in chat once this session's git/API work
is done**, regardless of scope. A token pasted into a chat transcript should be
treated as compromised the moment it's typed, not evaluated on whether this
particular session misused it.
