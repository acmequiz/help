# Change many questions at once

The tools for any time, under **Build**, change or check many questions together: bring back what was set aside, change questions by rule, split them into collections, and look for duplicates. They are for project managers, organization admins and ACME.

## Reserve and removed

**Reserve and removed** holds two lists:

- **Reserve (N)**: questions set aside when a verse had more than its target (by Trim, for example). They aren't in the editor, counted, exported or published.
- **Removed (N)**: questions removed from the project. Generated quotes are left to their Quote List.

To bring questions back:

1. Choose the Reserve or the Removed list.
2. Check the questions you want, or check the box at the top for all of them.
3. Choose **Bring back N**. They return as they were.

Questions can be brought back from Removed after a release too.

To empty the Reserve, choose **Purge the Reserve** and confirm with **Purge N**. The purged questions are removed, so you can still bring them back from Removed.

A question marked **No matching type** came from another organization's project, in a kind of question this organization doesn't use. Purge it, or bring it back and change its type.

## Change many at once

**Change many at once** picks questions by a rule, shows the matches, and changes or removes them all.

1. At the top, choose how the changed questions are kept under **Changed questions are**: **Approved** (changes apply at once, with no sign-off), **Waiting for sign-off** (each change becomes your edit, for someone else to sign off) or **Held for review** (anyone may sign it off, you included).
2. Under **Which questions**, choose any of these; a blank one matches everything:
    - **Type**, **Collection**, **Book**, **From chapter** and **To chapter**.
    - **On a Quote List**: only questions whose passage is on the Quote Lists you choose.
    - **Question text** and **Answer text**: **Starts with**, **Contains**, **Ends with** or **Matches pattern**, with **Whole words only** if you like, and their number of words.
    - **Length**, to order the matches **Short first**, **Average first** or **Long first**, and **Take**, to keep only so many of them, with **Spread over verses**.
3. Check the matches. The count is what will change: questions that already have what you set are left out.
4. Under **Change or remove them**, choose **Set type to** or **Set collection to** (anything you don't change stays **Leave as is**), then **Change N questions** and confirm.

To remove the matches instead, leave everything **Leave as is** and choose **Remove N questions**. A question with a change waiting for sign-off is left alone.

![Change many at once: a rule with On a Quote List chosen, the matching questions and Set collection to.](../../assets/en/change-many-rule.png)

Name a rule under **Name this rule** and choose **Save rule** to use it again; **Load a saved rule** brings it back. **Clear** clears every choice, so all questions match.

**Recent changes**, under every tool, lists each change made to many questions. Before the first release, **Undo** puts the questions back, except those changed since. After the first release, changes made here become edits that go through sign-off like any other.

**Clear collections** takes every question out of its collection (they become Unassigned), to start the split over.

The **Fix text** tab finds and replaces words in the matching questions, or has AI find issues in them to fix.

## Split into collections

The **Split into collections** tab, shown once the project has collections, divides the questions among collections. Each type, chapter and verse is spread in the same proportions, as far as its count allows.

1. Under **Questions to split**, choose **Questions with no collection** or **All questions**.
2. Under **Split by**, choose **Percentage** or **Number of questions**, then give each collection its share. Percentages must total 100%. By number, any not given out stay where they are. **Add a collection** adds a row; **Add a new collection** makes a new one.
3. To put quote questions in one collection first, check **First put questions on Quote Lists in one collection**, then choose **Of these types**, **On these Quote Lists** and **Into**. Those questions go to that collection before the rest are divided.
4. Choose **Preview**, check the counts by collection and type, then choose **Move N questions**.

Before the first release a split is one change that **Recent changes** can undo.

## Possible duplicates

**Possible duplicates** looks for approved questions that may ask the same thing: the same answer and much the same words, or nearly the same words in one chapter. Questions whose wording names different places (verse or chapter) are told apart. No AI is used.

1. Choose **Find possible duplicates**; later, **Look again**.
2. Each pair says why it was found: **Same answer** or **Same words**. Choose a question's reference to open it, then change or remove it.
3. If the two are fine as they are, choose **Not a duplicate**. The pair is hidden for good.

## Type balance

To see whether each type has its share, open the Overview's **Type mix** tile and choose **Details**. **Type balance** shows each type's share against its **Target**: in the whole **Project**, in each collection, and the chapters where it falls under half its share (**Low in chapters**). Red marks a share under half the target. To change the shares, see [Collections and targets](collections-and-targets.md).
