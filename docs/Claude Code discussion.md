## Claude Code discussion and info

## Claude

- **Claude Code:** if you also run it in a terminal on your PC, don't count on that box applying there. It uses its own instruction file, called `CLAUDE.md`.

## You

Ahhhhh !!  Okay, I'm finally going to ask you about this... I tried to figure it out by reading doc pages, but it was TMI ...

So... at this point, I always interact with you via web interface, usually using Helium browser.
I tried using the desktop version, but it lacked a couple of features that I use constantly; in particular:

* re-mapping Enter so that it does Enter, not Send
* the extension that lets me save current conversation as a `.md` file, with attachments, images, etc included


However, when I first signed up for the Pro account, it mentioned "Claude Code", but at the time I just wanted to get the Pro account activated so I could get longer access times with you and the project we were working on (and that was successful).

I've been following a couple of Claude-related groups on reddit, and people seem to typically be doing their development with "Claude Code", not bare web interface... although, they have also commented in various ways, that "Claude Code" costs more in resources to run, than the plain web interface...

So... could you please provide a *concise*... ummm... vision??  of what is gained and what is lost by using "Claude Code" vs my familiar interface??

## Claude

**What you'd gain**

Claude Code is a program that runs in a terminal window, inside your project folder. It works on your real files instead of copies you upload and download.

- **Direct edits:** it patches your files in place, which matches your preference.
- **Running things:** it can run `make`, clang-tidy, cppcheck and your Python scripts, read the errors, and fix them without you pasting output back.
- **Whole-project view:** it can search all your files itself, so I'd stop guessing at code I can't see.
- **Standing rules:** a `CLAUDE.md` file in each project holds your rules, so they load every session.

**What you'd lose**

- **Your two extensions:** the Enter remap and the save-as-`.md` export won't work in a terminal. Its conversation records are stored differently.
- **Visual comfort:** it's text in a console, with no inline images or file cards.
- **Cost:** your Reddit readers are right. It reads many files and loops through build-fix cycles, so it burns your Pro usage allowance much faster than chat. I haven't checked current Pro limits, so look at the plan page before committing.
- **Risk:** it changes files without you applying anything by hand, so it should only run in folders under git. Yours already are.

**My suggestion**

Keep the web chat for discussion, design questions and learning. Try Claude Code on one small, self-contained project for a week, and watch your usage. If it's worth it, the install steps are on the Claude Code docs page.

## You

Excellent!!  Thank you, I will save this and consider...

## Claude

You're welcome, Derell. If you do try it, I can help with the install and with a starter `CLAUDE.md` built from your coding rules.
