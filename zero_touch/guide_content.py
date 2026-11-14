"""Starting articles for the Zero Touch Guide. They can be edited in the system;
an article that already exists is never overwritten."""

import frappe

ARTICLES = (
	(
		"1. Getting started",
		"What Zero Touch does and where everything is.",
		"""
Zero Touch reads a business document (an invoice, a quotation, a form) and prepares an ERPNext record from it. You check what was read, then create it.

**It only creates drafts. It never submits anything.**

## The four steps
1. **Upload** a document and choose its type.
2. Zero Touch **reads** it in the background.
3. You **review** and correct the values.
4. You click **Create** and a draft is made in ERPNext.

## Screens
Open the **Zero Touch** workspace.

| Screen | Use it to |
|---|---|
| Document Inbox | Upload documents and follow their status |
| Review Center | Check the values and create the draft |
| Processing Monitor | See what is waiting, processing or failed |
| Document Scanner | Turn a file or a recording into text, and translate it |
| Document Types | Set up what to read from each kind of document |
| Zero Touch Settings | Main options |

## Roles
| Role | Can |
|---|---|
| Zero Touch Uploader | Upload documents and see their own |
| Zero Touch Reviewer | Review documents and save values |
| Zero Touch Manager | Set up document types and reprocess |
| Zero Touch Admin | Manage settings and reading providers |

You only see documents of companies you have access to.
""",
	),
	(
		"2. Upload a document",
		"Send a file to be read.",
		"""
1. Open **Document Inbox**.
2. Click **Upload Document**.
3. Choose the **Company** and the **Document Type**.
4. Choose the file and click **Upload**.

**Accepted files:** PDF, JPG, PNG, TIFF, CSV, XLSX, DOCX. The size limit is set in Zero Touch Settings.

A file you already uploaded is marked **Duplicate**.

## For a better result
- Use a flat, sharp, well-lit scan.
- Upload one document per file.
- Choose the matching Document Type, because it decides which labels are searched for.
""",
	),
	(
		"3. Review and create the draft",
		"Check what was read, correct it and create the record.",
		"""
1. Open the document and click **Open Review**.
2. Compare each value with the page preview. **Confidence** and **Source text** show how sure the reading is and where it came from.
3. Correct anything wrong, and fill what is **Still missing**.
4. For records marked **not linked**, pick the matching one.
5. Check the item rows. Use **Add Item** or **Remove** if needed.
6. Click **Save Review**.
7. Click **Create** and confirm.

## Items that do not exist yet
**Create missing items** makes a service item for each row whose name is not in ERPNext. You need permission to create Items.

## Good to know
- Fields marked **ERPNext fills** are set by ERPNext, not read from the file.
- A new Customer or Supplier can be created with the draft when none matches.
- If the totals do not add up, creation is stopped so you can correct them.
- The draft is created under your name. Open it in ERPNext, check it, and submit it yourself.
""",
	),
	(
		"4. Statuses and the Processing Monitor",
		"What each status means and what to do.",
		"""
| Status | Meaning | What to do |
|---|---|---|
| Received, Queued | Waiting to be read | Wait |
| Processing | Being read now | Wait |
| Pending Review | Ready for you to check | Review it |
| Ready to Create | Reviewed | Create the draft |
| Created | The draft exists | Open it in ERPNext |
| Failed | Reading or creating did not work | Read the reason, then **Retry** |
| Duplicate | The file was already uploaded | Open the first one |
| Cancelled | Stopped on purpose | Nothing |

## Buttons on a document
- **Download Original**: get the uploaded file.
- **Re-run Extraction**: read the file again, after you changed the Document Type setup.
- **Retry**: for a failed document.
- **Cancel Document**: stop it. A reason is required.

The **Processing Monitor** lists documents with their status, stage, attempts and reason. Failed reads are retried automatically up to the limit in Settings.
""",
	),
	(
		"5. Set up a Document Type",
		"Tell Zero Touch what to read from a kind of document.",
		"""
1. Open **Document Types** and create or open one.
2. Enter a **Document Type** name, such as Quotation.
3. Choose the **Target DocType**, the record to be created.
4. Leave **Company** empty to use it for all companies.
5. Click **Fill Required Fields** to add the mandatory fields.
6. For each row, choose the **Source**:
   - **From document**: type the label exactly as printed, in **English** and/or **Arabic**.
   - **ERPNext fills automatically**: nothing is read.
7. Tick **Enabled** and **Save**.

## Tips
- The label must match what is printed on your documents. This matters most for good results.
- Custom DocTypes and custom fields work too.
- After changing a setup, use **Re-run Extraction** on a waiting document.
""",
	),
	(
		"6. Document Scanner",
		"Get text from a file or a recording, and translate it.",
		"""
The scanner is for text only. It does not create ERPNext records.

## From a picture or PDF
Choose **Image or PDF**, select the file, and click **Upload and extract**. You can edit the text.

## From audio
Choose **Audio file or recording**, pick the spoken language, then upload a file or use **Start recording** and **Stop recording**. Recording needs microphone permission and a secure (HTTPS) address, or localhost.

## Translate
Choose a target language and click **Translate**. Use **Copy text** or **Copy translation**.

Your scans are kept under **Saved Scans**.
""",
	),
	(
		"7. Settings and common problems",
		"Main options and what to check when something fails.",
		"""
## Zero Touch Settings
- **Enable Zero Touch Processing**: the main switch.
- **Maximum File Size**, **Allowed Extensions**, **Maximum Pages**: upload limits.
- **Tax Account (VAT)**: the account used for tax read from a document.
- **Enable AI Extraction**: uses a local Ollama vision model to improve the reading of scanned pages.

## Common problems
| Problem | What to check |
|---|---|
| A document stays Queued | The background worker must be running |
| No text from a scan | Tesseract with English and Arabic must be installed on the server |
| A value is not found | The label in the Document Type must match the printed one |
| No Re-run Extraction button | It shows only while a document waits for review |
| First audio transcription is slow | The speech model is downloading |
""",
	),
)


def sync_guide() -> None:
	"""Add missing guide articles. Edited articles are left as they are."""
	for position, (title, summary, markdown) in enumerate(ARTICLES, start=1):
		if frappe.db.exists("Zero Touch Guide", title):
			continue
		frappe.get_doc(
			{"doctype": "Zero Touch Guide", "title": title, "summary": summary,
			 "sort_order": position * 10, "content": markdown.strip()}
		).insert(ignore_permissions=True)
