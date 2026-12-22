# Machisora Engine

**English · [Tiếng Việt](README.vi.md)** · [Website](https://machisora-account-web.onrender.com/) · [All releases](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases) · [Report a bug](https://forms.gle/arzF1DTwA8Aimizh8)

Machisora is an AI assistant for Windows and Android by **Caeloria Studio**. On a PC, use it to open applications, ask questions about documents or review C# code. On a phone, scan a page, check the recognized text against the image and ask questions in chat.

## Official downloads

| Platform | Installer | Before you start |
| --- | --- | --- |
| Windows x64 | [Machisora-Engine-Setup.exe · v1.0.4](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases/download/v1.0.4/Machisora-Engine-Setup.exe) | The integrated local AI setup downloads a model of about 2.5 GB plus the CPU or CUDA runtime on first use. |
| Android 8.0 or later | [app-release.apk · v1.0.3](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases/download/v1.0.4/app-release.apk) | The APK includes Local Light and the text recognition models. Allow space for installation and free memory for inference. |

The [v1.0.4 release](https://github.com/Machimoe-hoshiyomi/Machisora-Engine-Release/releases/tag/v1.0.4) updates Windows. Its APK is identical to Android v1.0.3. If you already have Android v1.0.3, you can skip reinstalling it. Both apps offer English and Vietnamese interfaces and a guest mode.

## What's new in v1.0.4

### Windows (v1.0.4)

- Pick a local file, view its source alongside the conversation and ask about PNG or JPEG images and scanned PDFs. When an answer cites a page or line, use it to check the original.
- Assistant tracks corrections within each chat and distinguishes a new topic from a request to rewrite the previous answer. Use `/memory clear` to clear the current chat’s temporary memory while keeping its visible history.
- The new desktop layout brings Assistant, Docs and Coding together. Press Enter to send or Shift+Enter for a new line.

### Android (v1.0.3)

- The included Android build continues to offer Local Light, the OCR library and chat attachments from images and PDFs.

## Windows

Run the installer and launch Machisora. Use the floating Orb for a quick chat or open the main window. Choose **Set up Local AI** to use Qwen3 4B Instruct 2507. If you already run a local model in LM Studio, select LM Studio in AI settings.

| Area | Try this | What to expect |
| --- | --- | --- |
| Assistant | Enter `open notepad`. If the app list is out of date, enter `refresh apps`. | Machisora opens the application or asks you to choose between matches. |
| Docs | Allow file discovery and reading for a folder. Pick a document or search by name, open it and ask “When does the meeting start?” | Machisora uses the open document to summarize its contents or answer follow-up questions. |
| Coding | Select a workspace, one primary `.cs` file and up to two supporting files. | Ask about the selected source or leave the input empty to run **Explain**, **Analyze** or **Suggest**. |

**Reading a document.** Docs supports TXT, Markdown, DOCX, PDF, PNG and JPEG. Machisora reads the PDF text layer first and can recognize up to 20 pages without extracted text in one pass. Check for skipped-page warnings. Try `docs ask What is the invoice number?` to explicitly query the open document. If you still use Windows v1.0.3, upgrade to read images and scans.

**Reviewing code.** Coding uses Roslyn to inspect the selected C# source and requires .NET 10 on the computer running it. Machisora leaves your files unchanged and does not execute your program. Check proposed changes in the actual project.

The sidebar lets you search earlier conversations and export a chat as Markdown. Export any guest conversation you want to keep before you exit.

## Android

1. Open **Assistant** to chat with Local Light (Qwen2.5 0.5B Instruct). Use the sidebar to return to an earlier conversation.
2. In **OCR**, choose an image or a PDF of 1–20 pages. Crop or rotate an image if needed, then scan.
3. Compare the recognized text with the original. Check identifiers, amounts, dates and table rows carefully. Correct or copy the text. Sign in to save the document and reopen it from the OCR library.
4. Attach the text to chat. Try “What is the invoice number?” or “Summarize the three main points.” The app retrieves relevant passages for the question. For long documents, the model receives an excerpt that fits its context.

For example, a scan containing only `Invoice No. A-1029` gives you an invoice number to verify. That line alone cannot establish what was billed or how much was paid.

## Data and accounts

- **On-device use.** After model setup, local chat can work offline. Text recognition and OCR document retrieval also run on the device. Downloads, sign-in, sync and update checks need a connection.
- **Windows permissions.** File discovery, reading content and allowing content to be sent to a cloud provider have separate controls. Grant access only to the folders you need.
- **Guests and accounts.** Windows guest history ends when the app exits. Sign in for account-specific storage. Sync settings let you choose chats and OCR documents with page images. Enabling sync sends the selected data to the account service. Sync excludes guest data, model files and folder permissions.

## Updates and troubleshooting

From v1.0.3, open **What's new** to check for updates and choose when to install. If an update has not appeared in the app yet, use the direct downloads above. Windows checks the installer’s SHA-256 digest and product version. Android checks the APK and its signature. If you have an earlier version, use the download above for the first upgrade.

| Symptom | What to check |
| --- | --- |
| Windows asks to set up local AI | Check the selected provider and download progress in AI settings. For LM Studio, check that the local server is running with the selected model loaded. |
| Docs cannot find a file | Check the folder permissions, file name and format. When switching documents, select and read the new file before asking a question. |
| The scan contains mistakes or missing text | Use a straight, well-lit image. Compare the answer with the original page before relying on any figures. |
| Android reports low memory | Close memory-intensive apps and try a smaller image or a shorter PDF. |

When you [report a bug](https://forms.gle/arzF1DTwA8Aimizh8), include the platform, app version, AI mode, steps, expected result and actual result. Remove personal information, access codes and private document content from screenshots.

## Caeloria Studio

Machisora began as a university software engineering project and continues as an independent project.

| Team member | Contribution |
| --- | --- |
| Machan | Project lead, architecture, primary development and UI/UX |
| Nghia6767 | UI/UX |
| Schmidley | AI evaluation, testing and hardware |
| Winter | Operations, logistics and testing |
