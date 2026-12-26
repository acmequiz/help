# Backup and takeover

Backup and takeover is where you make sure the event survives if this computer fails. You pick a backup drive, Director copies the event to it a few seconds after every change, and another computer with Director can take over from that drive. The director signs in on that computer, or readies it before the event. It is in the **Current event** group of the menu.

Do this before the event starts, and ready a second computer.

## What you can do here {#what}

- Pick the backup drive, or change it.
- See when the last copy was made and what is copied.
- See whether takeover is ready, and remove a readied computer.
- Print the director's sheet.
- Read what to do if this computer fails.

## The backup drive {#drive}

The tile **Backup drive** starts with no drive picked, and says that every change is copied to the drive a few seconds after it is made, so another computer can take over if this one fails. Press **Pick the backup drive** and choose the drive or a folder on it. Once a drive is picked the button reads **Change the drive**.

The tile then shows these rows:

- **Drive**: the drive's name, and whether it is copying, or was taken out.
- **Last copy**: when the last copy was made, or “Not copied yet”.
- **What is copied**: the event folder, with the setup, teams, check-in, schedule and its revisions, and results.
- **Not copied**: the takeover key. It stays in this computer's key store, with your ACME account and on the computers readied for this event. The drive holds it only locked.

If the drive is taken out, the tile says when copying stopped. Plug it in and the copying goes on.

!!! screenshot "director-backup-drive"
    The Backup drive tile after a drive is picked, with its rows.

## The event folder {#folder}

The tile **Event folder** shows where everything about the event lives. The folder is chosen when the event is made. Director writes to it at once on every change, and the backup drive copies it.

## Takeover ready {#ready}

The tile **Takeover ready** says whether another computer can take over: by sign-in or with a readied computer. It shows **Takeover ready** or “Takeover not ready”, with when Director last checked. Director checks again at each sync. When it is not ready, the tile says why.

Ready a second computer before the event. On that computer, sign in as the director, plug in this event's backup drive, open **Take over as hub** and press **Ready this computer**. It can then take over even with no internet. See [Events](events.md#take-over).

The tile lists the readied computers, each with when it was readied and a button to remove it. When you remove one, it can no longer take over this event, and Director makes a new takeover key for the backup drives and the cloud copy. Director then asks “Was this computer lost or stolen?” If it was, answer “Yes” and restore the event, so that old backup drives and that computer no longer open it.

After you remove a computer or reopen the event, a backup drive that was not plugged in still opens with the old takeover key. The tile lists such drives. Plug each one in so that Director copies to it again, or wipe it and press “It's wiped”.

!!! screenshot "director-backup-ready"
    The Takeover ready tile with one readied computer.

## The director's sheet {#sheet}

The tile **Director's sheet** makes one page for the head table. It holds the Event Code, the hub check, the rooms and the backup drive. Press **Print the director's sheet**. It prints only and never saves a file. The hub's first start makes the Event Code; until then the tile says so and offers “Open Rooms”, which opens [Results](rooms.md#hub), where you start the hub. Read more in [Printing](printing.md#sheet).

!!! screenshot "director-backup-sheet"
    The Director's sheet tile with its Print the director's sheet button.

## If this computer fails {#fails}

The tile **If this computer fails** lists the steps:

1. Take the backup drive to any computer with Director.
2. Choose **Take over as hub** and sign in as the event's director, or use a computer readied for this event, which takes over even with no internet.
3. Rooms and helpers reconnect by themselves.
4. Every match and result on the drive comes along, and nothing is typed again.

See [Events](events.md#take-over) for taking over as hub.

!!! screenshot "director-backup-fails"
    The tile with the steps to take over if this computer fails.

## See also {#see-also}

- [Events](events.md): taking over as hub and restoring.
- [Rooms](rooms.md): starting the hub.
- [Printing](printing.md): the director's sheet.
- [Helpers](helpers.md): joining and the Event Code.
