# Claude skill for coding rules

## You

Hey Claude, can you help me make a skill?

an email from Claude Team suggested that I ask this...
Why don't we collect the various generic rules that I've specified over the past few months, and condense them like this...

Here are some of the rules that I recall at the moment; you may find more in your memories, or in the CA handoff document...

* My brace-positioning rules for C++ code
* Comments on any non-trivial code that you write (remember "concise")
* Remember "concise" when explaining things to me; any description that runs more than about 20 screen lines, or more than a couple of paragraphs, is likely to appear as muddy rapids to me


Gods, I know there are more, but I can't find them right now...
Can you assist with this??

## Claude

I'll gather your rules from what's on file, including the CubicAdventurer (CA) notes, then draft the skill for you to review.

The draft is in the card above, for you to review and save if it looks right. I built it from your stored preferences and CubicAdventurer (CA) project notes.

- **CA handoff document:** I didn't open it. If it has more rules, attach it here and I'll fold them in.
- **Broadened rules:** a few came from CA, such as no em-dashes, the `Claude:` comment prefix and plain `- ` changelog lines. I applied them everywhere, so strike any that should stay CA-only.
- **"Be concise":** a skill is only loaded when it seems relevant. For rules you want in *every* chat, also put them in your personal preferences in Settings.

## You

regarding the handoff document(s)... I deleted older ones, not realizing that more-recent ones had older material removed... so those (at least in CA) are of no value in this discussion...

* Broadened rules: I agree with this... I don't think that *anything* that we discussed in CA, would be local only to that project...
* skill loading and relevance... 

        - any of these rules that we just discussed, would be relevant any time that we are talking about coding, in any context... 
        - I could probably extract a portion of this that would apply in *all* chats... 
hmmm... however, "derell-house-rules" sounds like a global setting, not a code-centric setting...
Anyway, how, exactly, would I "put them in your personal preferences in Settings" ??
Should I just copy-and-paste into "Instructions", on the Settings -> Your Claude page??

## Claude

**Yes, paste it there.** Go to Settings, then "Your Claude", and use the "Instructions" box. What you put there applies to all of your conversations.

Put only the everyday rules in that box, and leave the code and document rules in the skill. Here is the all-chats portion:

```
- Be concise: no more than a couple of paragraphs or about 20 screen lines.
- Use plain language. Define uncommon acronyms and technical terms.
- Deal with one thing at a time.
- Don't re-explain routine steps I already know.
- For home repair or remodeling, recommend a licensed specialist, never a
  handyman, and give me the exact trade name to search for.
```

Add this below whatever is already in the box.

You're right that "derell-house-rules" sounds global. If you like, I can redo it as **derell-coding-rules**, limited to code, scripts and software documents. You would then remove the old one so the two don't overlap.

## You

Yeah, do that (rename the rule set)
ITM, I'll copy a couple of other details into the "all-chats" Instructions:

* No em-dashes in documents; use a plain hyphen.  Windows programs don't understand em-dashes

## Claude

The renamed set, **derell-coding-rules**, is in the card above. If you save it, remove **derell-house-rules** so the two don't overlap.

Your em-dash line is good to add. These two are also worth adding to the all-chats box, since the image rule isn't in the coding set:

```
- No em-dashes in documents; use a plain hyphen.
- For images you composite or edit, check that the result meets my
  requirements before showing it to me.
```

## You

Okay, that is done, including deleting the original skill block.

So, the instructions in ** Your Claude -> Instructions ** will *always* be read by you when starting a new chat, without handoff documents or others??

## Claude

**Yes.** Text in that box is applied to all of your conversations, with no handoff document needed.

- **Following them:** I can still slip, as with your brace rule. A short reminder is enough when I do.
- **Coding rules:** these are different. The skill is loaded only when the chat looks programming-related, so if I seem to have missed it, say "use derell-coding-rules".
- **Claude Code:** if you also run it in a terminal on your PC, don't count on that box applying there. It uses its own instruction file, called `CLAUDE.md`.

