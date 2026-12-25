# Kiosk

Kiosk is the screen in the lobby: a computer or a TV box that shows standings, this round's rooms, live scores, approved photos and your announcements. This screen of Director is where you see which lobby screens have joined, choose what each one shows, preview it, and put announcements along the bottom.

Kiosk gets everything from Director, nothing from the rooms or the cloud. Never on Kiosk: question sets, quizmaster names, and quizzers hidden by their coach. Walk-ins are named.

## What you can do here {#what}

- See the lobby screens that joined this hub, and when each was last heard.
- Choose the pages each screen shows, for this event.
- Preview a page as the screen shows it.
- Remove a screen that is gone.
- Set the host's logo and the language the screens show.
- Send an announcement to every screen, and take it off.

## Lobby screens {#screens}

Start Kiosk on a computer or a TV box on the event's network. It joins this hub and shows up here. Until one does, the screen says so, with the steps: start Kiosk, type the Event Code from the top of this window, and, if Kiosk asks for Director's address, type the one shown (or the one on [Helpers](helpers.md)). Start the hub first: it makes the Event Code. The tile **Lobby screens** says how many joined, and lists them in a table with **Screen**, **Joined by**, **Showing now**, **Last heard** and a **Preview** and a **Remove** button for each. Under what a screen is showing, a line says how many of its pages are on, such as “4 of 6 pages on”. The word under **Last heard** says whether the screen answers now, or when it was last heard.

A screen whose Kiosk is an older version than Director shows **Needs an update** under its status, with the two versions. Kiosk does not update itself: install the new version on that computer. A Kiosk that does not report its version is not flagged.

**Remove** takes a screen off the list. It would list itself again at its next report. A screen that is not on the list yet cannot be removed.

!!! screenshot "director-kiosk-screens"
    The Lobby screens tile with a screen that joined, its status, and the Preview and Remove buttons.

If another computer has taken over as hub for this event, no lobby screen is listed here. Look on that computer.

## No network at the screen {#no-network}

A Kiosk with no network joins by a USB drive that goes from the screen to the head table and back. Carry the drive to the head table yourself. Someone who handles the drive on the way could swap the request for their own, so the person who set up the screen carries it to the director, and the director checks that the request shows the name typed on that screen.

## What a screen shows {#pages}

Press **Preview** on a screen to see it. The tile with the screen's name shows a page as the Kiosks are sent it, made from the same feed and standings, so it holds nothing a Kiosk is not given. Under **Preview a page**, press the name of a page to see it. Kiosk keeps its own look; the preview shows the words and the order.

The tile named “What” and the screen’s name and “shows” has a checklist of the pages the screen shows, in turn: **Welcome**, **Now playing**, **Team standings**, **Individual standings**, **Next top match**, **Bracket** and **Photos**. Check a page to put it on, and uncheck it to take it off. Kiosk shows the pages in the order they are listed: drag a checked page to move it, or use its Move up and Move down buttons. A screen shows at least one page, so the last one cannot be turned off. A change reaches the screen within a few seconds. Pages are picked for this event only. The page of photos is skipped until a photo is approved.

!!! screenshot "director-kiosk-pages"
    The preview of a page and the checklist of pages a screen shows.

## Kiosk look {#look}

The tile **Kiosk look** sets what the lobby screens of this event show around every page. The event starts with the look in [Settings](settings.md#kiosk-look), copied once when the event was made; a change here is for this event only, and leaves Settings and your other events as they are.

1. Press **Pick a logo** for your organization's logo, and choose a PNG or JPEG. A file over 500 KB is refused, and so is a picture more than 4,096 pixels on its long side. A picture over 1,024 pixels on its long side is made smaller to 1,024, and Director keeps its own copy of 500 KB or less, never the file itself. Press **Remove** to take it off.
2. Under **First color** and **Second color**, pick the two colors, then press **Save colors**. Press **Remove colors** to go back to the lobby screens' own colors.
3. Press **Pick the host's logo** and choose a picture the same way. Press **Remove** to take it off.
4. Under **Language**, Director says which language the screens show. It takes it from the season modules of the event's divisions. If none has been read yet, it says so and uses English.
5. When the divisions' season modules differ, choose the language yourself: **First division's**, **English** or **Español**. Your pick stays until you choose **First division's** again.

Everything on this tile is kept with this event. A change reaches the screens within a few seconds. If the hub is not running, they show it when it starts.

## Announcements {#announcements}

The tile **Announcements** sends a line along the bottom of every page on every screen, within a few seconds. Type it in **Announcement**, pick **Until** when it comes off, or **Until I remove it**, and press **Send to Kiosk**. A line from Schedule’s “Announce the room changes on Kiosk” lands here too.

If the words read like a quizzer’s name, Director warns you, because every lobby screen will show it. Change the words, or press “Send anyway” to send it as it is.

Under **On Kiosk now**, each announcement says who sent it and when, and when it comes off. Press **Remove** to take it off at once. Under **Earlier today**, the announcements that came off stay on the list, with who took them off or that they came off at their time.

!!! screenshot "director-kiosk-announcements"
    The Announcements tile with a line typed, the Until choice, and one announcement on Kiosk now.

## Keys {#keys}

- ++tab++ moves between the buttons, the checklist and the announcement box.
- ++space++ checks or unchecks a page.
- ++ctrl+k++ finds any command by name.

## See also {#see-also}

- [Schedule](schedule.md)
- [Rooms](rooms.md)
- [Messages and help](messages.md)
