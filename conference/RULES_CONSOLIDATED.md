# Consolidated conference rules

## Which rules govern this paper

The organizer requires the Atlantis Press / Springer Nature template. For LaTeX, the supplied author template, quickstart.pdf and authinst.pdf select svproc. IEEE appears in the imported manuscript only. Quick Start.pdf (with a space) and SPLNPROC Technical Instructions.pdf concern Word; editor/ assembles an entire volume. Use conference/venue.txt for the dated conference-specific instructions and source URL.

## Submission and typesetting gates

- Submit an English PDF of 8–12 pages including the references through METEOR. Enter all authors and affiliations. An accepted paper needs revision, registration and presentation. Check current portal access separately from the published deadline.
- Use one column, 122 × 193 mm text on 155 × 235 mm trim. Keep class typography. The slide deck's 4.40 cm margins concern Word. Suppress printed page numbers and running furniture, avoid blank pages and proofread the final PDF. Preserve vendor files; use installed aliascnt and remreset first.
- Use title case. Put a subtitle below the title in smaller type if used. Give full publication names in given-name/family-name order, English department, institution, city and country, matching affiliation indices, corresponding author's asterisk and email. The deck defaults to the first author. Supply ORCID only if verified. The conference requests author metadata; double-blind manuscript requirements are unspecified. Confirm any portal-specific instructions.
- Use a self-contained abstract. authinst.pdf requests 150–250 words; author.tex illustrates 70–150; the Word template illustrates 15–250. Target 150 whitespace-delimited words. Avoid abstract citations or spell out the full reference if unavoidable. Include at least three comma-separated keywords inside the abstract.
- Nest headings without skipping levels; keep at least two lines of following text. Number sections and subsections consistently. Word examples use unnumbered run-in lower levels, while the slides show deeper numbering. Use only two numbered levels here. Use native lists, equations, labels and cross-references.
- Number figures and tables in order, cite near first use, keep captions on the same page, figures captioned below and editable tables above. Fit the type area. Prefer vectors for diagrams, embedded fonts, grayscale legibility, 0.5 pt minimum lines, 8–10 pt figure lettering. Scanned line art needs 1200 dpi, photos 300 dpi at final size. pdfTeX accepts PDF, PNG and JPEG.
- Use a consistent Roman-script bibliography after the conclusion and declarations. Cite every entry. authinst.pdf prefers numbered citations with an alphabetical list and recommends spmpsci or spphys for computer science. Use the supplied spmpsci.bst here. Verify names, venue, year, identifiers and page ranges against primary records.
- Word instructions suggest surname plus short title for the Word file; no equivalent PDF naming rule appears. ftpinfo.txt specifies binary transfer for DVI/EPS/PDF/PS and ASCII for CLS/IST/STY/TEX/BST/TXT when copying the historical package. The submission channel is METEOR.
- Confirm originality, no simultaneous consideration elsewhere, sources, permission to reproduce face imagery, funding and competing interests. The conference gives no numeric similarity cutoff. The archived plagiarism-check PDF cannot certify this revision.

## Structure and evidence review

The conference requires title, abstract, keywords, method, results and references. Suggested editorial allocation (flexible, no official section quotas): front matter and introduction 1–2 pages, related work 1, method and protocol 2–3, results and limitations 3–4, conclusion, declarations and references 1–2. Explain the comparison, sampling unit, split, fixed threshold, checkpoint selection and uncertainty before interpreting performance. Inspect the compiled floats and bibliography in sequence.

The current evidence is paper/experiments/ffpp-c23-pilot/. Use config.json for protocol, paper_model_performance.csv for seed 42, paper_bootstrap_ci.csv for paired intervals, and paper_repeated_seeds.csv for fixed-subset variability. The older pilot_evidence.md and figures/pilot_*.tex describe a separate 200-video experiment. paper/main.pdf and its auxiliary files are legacy IEEE output. Neither the earlier manuscript nor paper/cad.pdf supplies new experimental evidence. External transfer, official c40 and component-only ablations remain unmeasured. Report only completed work. Never turn missing disclosures into a declaration on behalf of the authors.

Source inventory matches the last editorial review.

## Source manifest

| Path | Type | SHA-256 |
|---|---|---|
| Proceedings_-_Author_guidelines__V8_20240304.pptx | pptx | `fba961509eca3cd7905630194e71d7d16b681e4acee521e153031d47fc3797c2` |
| Quick Start.pdf | pdf | `471e09f34800030d4c1755e4e91dcb6a0e75632e7bf65edc54b714b37456406f` |
| SPLNPROC Technical Instructions.pdf | pdf | `fa9dc2fb8d69ea2f43bb3eda2dd045df92d5ae54113b1fbe24c11772d24b5a8c` |
| authinst.pdf | pdf | `acf79dc348988e901ad49bafa423b81efb62d4363026c3f0e7b295f20d8e05b5` |
| authsamp.pdf | pdf | `5a5f5456ec1d331009af92a1c9bd4b843d8d380ff0d2148b3e2feff848588d6c` |
| conference/venue.txt | txt | `8a0407f177034244adbeb6ad3164a4c17fe9726ae5044b262d6e3c2965591b9f` |
| editor/edinst.pdf | pdf | `096c36fe62f2f01ba19b76a18dd661d28208e9d1c4f14916906dbbaac60c565b` |
| editor/editor.tex | tex | `8f06d37c1b3dd70f47b6cfbd92dc29b6f991d354d9a09e9138eed0f098dc01dd` |
| editor/edsamp.pdf | pdf | `cc799741a34eb469811da2c85069be3d75985eb32ea0f161f240b58534105ae4` |
| ftpinfo.txt | txt | `383325a23b84e491d183db9d728115bd8e8c62a3be581d282b467d018eaad31a` |
| history.txt | txt | `336ebfbf05ef67060becf63714c9073bcb94d0db4c9adabb90994e16b55c889b` |
| quickstart.pdf | pdf | `0fafe6ae7d16a28c07280e67903164e70cd40add84a83d2d7627564733b93f94` |
| readme.txt | txt | `2a283747992a443c90251f585e81dea1857e8bde0605caf5f9d8e18c6e12fd15` |
| refguide.pdf | pdf | `ee56763aa782417bbfac635a7b85125bb3de88d4c31d54797ea95596ee01338d` |
| splnproc2311.docm | docm | `1b7358d3f5f783e8fb2a0db194837ff637fda7aadeb7c27e953dac3df9725821` |
| splnproc2311_mac.docm | docm | `5f65f0c2103805bf7344f6c92d8ba64b39de5c32e5b0f965702cd1146f87b2f8` |
| styles/aliascnt.sty | sty | `6e26a2471a20a78cc6ff459c35d4d13fcab57103c95c21ec50df1e86f226e45f` |
| styles/bibtex/spbasic.bst | bst | `29b1212310e3c58b705725e97a8b56d7b904f8583106424b88d0c9a9ca0469db` |
| styles/bibtex/spbasic_unsrt.bst | bst | `9bc921f2dcefc53f9aef3c898c9de28eac19ca00288deab8869b01e69b906a5e` |
| styles/bibtex/splncs03.bst | bst | `4ae369ebc9451325e36410b35bbf5958bd71e91f06f3a3171efaf919f997424d` |
| styles/bibtex/splncs03_unsrt.bst | bst | `980d03c762e8d8583d58c683d1e22e055341a4837cb842906d07260461294a5f` |
| styles/bibtex/splncs_srt.bst | bst | `47e67ffe5db46ec8caa5dd061b0e1d5638832f06ff4fdd30c3529905d7a8df11` |
| styles/bibtex/spmpsci.bst | bst | `013368de6cc985cad2d30f76e6b2fa275822ccfa1e74751bc9a576812ec2542e` |
| styles/bibtex/spmpsci_unsrt.bst | bst | `6e124ff8fefb465c38f0a45963f65b7256776daac851b20a2d41ec14969e59a7` |
| styles/bibtex/spphys.bst | bst | `763ca46a4846468618846bcc8a8a431762b714709b635d7306a86788ce2b03bc` |
| styles/bibtex/unsrtnat.bst | bst | `30f09b547b27ee8b34b79e87a1af31a35894fd403694d5ce6c84e8ea0ca952f3` |
| styles/remreset.sty | sty | `d8b2679ec5c20723a4766690cd46b6bc0ffd20a6555205cefc1521ecb65794a4` |
| styles/svind.ist | ist | `dea5392e559154ef98b9774cd5b954ffcebd72f186df4a9ea7af87545c8da4f8` |
| styles/svindd.ist | ist | `f4633090accc4ecede87df31832f05368ae8b6a2894b8eb20ee8c5ec768d9e84` |
| styles/svproc.cls | cls | `c44824ffa40e21c2ce7f2bf706163fb977a10592795e4c057dee10e5e9f35163` |
| templates/author.tex | tex | `e453776c23f9dd683fcb95fb002bbe5e75f209479f5ac0792a097b3019bf801c` |
| templates/figure.eps | eps | `88119d2e94762f9375eb8325c1620b26481b5f05806a8465bc4c99a1a51f7d3b` |
| templates/figure.pdf | pdf | `9eea72fe3d017f592a864356710f7b2f5e68b015b3fc6443a5e56ad6aa9c961b` |

## Extracted source text

<details><summary>Proceedings_-_Author_guidelines__V8_20240304.pptx</summary>

<!-- extract Proceedings_-_Author_guidelines__V8_20240304.pptx fba961509eca3cd7905630194e71d7d16b681e4acee521e153031d47fc3797c2 -->
Author Guidelines for Proceedings

ATLANTIS-PRESS.COM

INTRODUCTION

Dear Author,
Please follow these simple instructions when preparing your final manuscript. This will not only help to publish your manuscript faster. These instructions are also essential to get your manuscripts indexed e.g. by Google Scholar or other abstracting and indexing services. Their own guidelines and our own experience have shown that following the rules described below are important. 

Thank you for publishing with Atlantis Press!


GENERAL


Use the template as provided. In particular:
Do not include page numbers, headers or footers;
Do not include blank pages;
Do not change the layout and margins of the Word template:
	(4.40 cm/Bottom: 4.40 cm/Left: 4.40 cm/Right: 4.40 cm)
Do not do changes to the Word template. Follow the template layout carefully.

Use a spell-checker and proof-read your manuscript before submitting:
Please note that the manuscript submitted to Atlantis Press is considered as final, complete, and camera-ready.  No changes can be made in the later stages. The paper will be published as provided.


INTRODUCTION AND GENERAL


FRONTMATTER
Title
Check that the manuscript title is in upper lower case, following APA Style:
Capitalize the first letter of each word including Nouns, verbs (including linking verbs), adjectives, adverbs, pronouns, and all words of four letters or more;
Other words including short (i.e., three letters or fewer) conjunctions, short prepositions such as “for”, “and”, “or” are lower case
Correct example: Texturization of Monocrystalline Silicon Wafers
Wrong example: TEXTURIZATION OF MONOCRYSTALLINE SILICONE WAFERS
Correct any spelling errors
If there is a subtitle, place it below the title but in a smaller font size
Authors and Affiliations
Enter all authors’ first name and surname and follow the “first name last name” format without any punctuation 
If the author has no last name, then repeat the first name e.g. “Abyasa” => “Abyasa Abyasa”. Note: Unfortunately, Google Scholar does not properly index publications with authors without a last name. 
Mark the corresponding author by adding an asterisk (“*”) after their name. If no corresponding author is marked the first author will become corresponding author by default. Reselection after publication is not possible.
Provide an email address for the corresponding author (mandatory)
Provide the affiliations for all authors with department name, [division], institution/affiliated university, city, country
Example: Sport Cancer Laboratory EA4670, Luminy Campus, Aix-Marseille University, Marseille, France.
Add the affiliation identifier (e.g. 1,2,3) in superscript to the matching author and affiliation in the correct order 
Please note that the department name and other affiliation details should be provided in English.
Abstract
Provide a complete and correct abstract summarising your work. Abstracts are mandatory
If you cite literature in the abstract, always refer to it explicitly and write out the whole citation (e.g. Surname, Initials (year), Article Title, Journal title/Book title, Volume Number (Issue Number), Page range)
FRONTMATTER

ATLANTIS-PRESS.COM

MAIN CONTENT

Keywords
Provide keywords capturing the main ideas of your manuscript. Keywords are mandatory
Separate the keywords with a comma (“,”)
A minimum of at least 3 keywords should be provided.

Body
All heading should be appropriately nested
All headings should be numbered in a consistent way (e.g. 1.1 & 1.1.1 & 1.1.1.1, etc.) in order to differentiate the headings
Do not jump levels of headings - e.g. do not include a 3rd level heading right after a 1st level heading
Ensure that the heading and at least 2 lines of content are displayed on the same page (i.e. avoid “orphans” and “widows”)

References and Citations
Every reference must be cited in the text
Citations should be formatted consistently in line with conference organizer guidelines (if any)

Lists, Tables, Figures
Use the standard list styles
Try to place any table and figures close to where it is cited and used
All figures and tables must be numbered in a sequential order and they must have a caption
The caption must include the number of the figure or table
Place the caption close to that figure or table and on the same page
Ensure that no text or other parts of the manuscript are hidden behind a table, list, or figure
Ensure that tables and figures fit the text area of the template's layout.
Tables must be included as Word or LaTeX tables in an editable format – they must not be included as pictures or screenshots 
MAIN CONTENT

ATLANTIS-PRESS.COM

BACK MATTER

References
Include the references at the end of the manuscript
The references must be formatted in a consistent style within the manuscript (e.g. use the standard style as outlined in the template or follow the guidelines by the conference organisers)
All references must be in Roman script
BACK MATTER

ATLANTIS-PRESS.COM
contact@atlantis-press.com


VERSION 20240304.V2.0
<!-- end extract -->

</details>

<details><summary>Quick Start.pdf</summary>

<!-- extract Quick Start.pdf 471e09f34800030d4c1755e4e91dcb6a0e75632e7bf65edc54b714b37456406f -->
Quick Start

                  Microsoft Word Templates for Springer’s
                      Computer Science Proceedings


1      Package Contents

The template package for Springer’s computer science proceedings contains the fol-
lowing files:

 splnproc2310.docm: sample Microsoft Word document with formatting macros.
 splnproc2310_mac.docm: A special version of the sample document for users of
  Microsoft Word for Mac 2016 and newer. Please note that the macros are NOT
  compatible with Microsoft Word for Mac 2011! However, a compatible template
  can be requested from our editorial.
 Quick Start.pdf: The file you are reading.
 SPLNPROC Technical Instructions.pdf: Detailed instructions on how to use the
  template and its macros.


2      Style Your Paper

If you have not yet started to write your paper, simply open the document
splnproc2310.docm and overwrite its sample contents with your data. Use the buttons
of the template’s custom ribbon to format additional elements.
   If you use copy & paste to transfer content from another document to the template,
please note that the original formatting of the pasted text will usually be retained. It
will not be automatically adjusted to the template’s predefined styles. In this case
you should select the pasted paragraphs and use the built-in macros to format them
according to the Springer standard.
   Finally name the document with your name and a short form of the title (e.g.,
Smith_TitleOfMyPaper.doc).


3      Activate the Macros

The activation of the template’s custom ribbon and macros depends on the security
settings on your individual system. If you encounter problems in activating the macros,
please check https://support.microsoft.com/en-us/office/enable-or-disable-macros-in-
microsoft-365-files-12b036fd-d140-4e74-b45e-16fed1a7e5c6 or the documentation of
the Microsoft Word version you are using.
<!-- end extract -->

</details>

<details><summary>SPLNPROC Technical Instructions.pdf</summary>

<!-- extract SPLNPROC Technical Instructions.pdf fa9dc2fb8d69ea2f43bb3eda2dd045df92d5ae54113b1fbe24c11772d24b5a8c -->
Instructions for Using the Microsoft Word
                  Proceedings Paper Template

1      Working with the Document Template

1.1    General Information
The template, splnproc2310.docm, has been designed for authors preparing a paper to
be published in one of Springer’s proceedings series. The template supports Word
2010 and newer. As Word for Mac 2016 does not support all features provided in recent
Word for Windows versions, a special template version splnproc2310_mac.docm is
provided for Mac users.
   Predefined style formats are available for all the necessary structures to be included
in the manuscript, and these formats can be quickly accessed using a custom ribbon
tab provided with the template.
   For a detailed description of how to prepare your text, illustrations, and references,
see the Author Guidelines for the Preparation of Contributions to Springer Computer
Science Proceedings.

       Please note that the template is provided as a sample document (.docm),
      while earlier versions came in the Microsoft Word template format (.dotm).

Authors who prefer to work with templates in the .dotm format can request this for-
mat from our editorial as well.

1.2    How to Style Your Paper
If you have not yet started to write your paper, simply open the document
splnproc2310.docm and overwrite its sample contents with your data. Use the buttons
of the template’s custom ribbon to format additional elements.
   If you use copy & paste to transfer content from another document to the template,
please note that the original formatting of the pasted text will usually be retained. It
will not be automatically adjusted to the template’s predefined styles. In this case
you should select the pasted paragraphs and use the built-in macros to format them
according to the Springer standard.
   Finally name the document with your name and a short form of the title (e.g.,
Smith_TitleOfMyPaper.doc).

1.3    Activate the Macros
The activation of the template’s custom ribbon and macros depends on the security
settings on your individual system. If you encounter problems in activating the macros,
please check https://support.microsoft.com/en-us/office/enable-or-disable-macros-in-
microsoft-365-files-12b036fd-d140-4e74-b45e-16fed1a7e5c6 or the documentation of
the Microsoft Word version you are using.

2        Using the Microsoft Word Proceedings Paper Template


2      What the Ribbon’s Commands Do

The ‘Springer Proceedings Macros’ ribbon mainly consists of buttons for the available
style elements in the template. All commands are applied to the highlighted text. If no
text is highlighted, the selected style will be assigned to the paragraph that currently
has the cursor in it.
    We recommend to first enter your text and then click the required button. For exam-
ple, if you have just typed your affiliation and you are going to continue with writing
your abstract, do not click ‘Abstract’ before having started a new paragraph. Other-
wise the abstract format will be applied to the address information, where the cursor is
still positioned.
    The descriptions below show you how the ribbon buttons work in detail.




                   Fig. 1. Custom ribbon ‘Springer Proceedings Macros’


2.1    How to Format the Header of Your Paper

Button            Effect                   Description
                  Formats the               This button does not work if more than one
                  contribution title         paragraph is selected.
                                            If a subtitle follows the title, the space after
                                             the paragraph is adjusted automatically.
                  Formats a                 This button does not work if more than one
                  contribution subtitle      paragraph is selected.
                                            The spacing between the title and the subtitle
                                             is adjusted automatically.
                  Formats the               This button does not work if more than one
                  authors’ names             paragraph is selected.


                  Formats ORCID ids         The current text selection is formatted as
                                             superscript.
                                            This button also checks for the correct syntax
                                             of the ORCID id ‘[0000-1111-2222-3333]’.
                                            Please note that ORCID ids will not be
                                             printed. In the eBook version, they will be
                                             replaced by a symbol that is hyperlinked to
                                             the related ORCID profile.

                         Using the Microsoft Word Proceedings Paper Template                 3


              Formats affiliation and       This button sets the paragraph format for any
              address information            affiliation information including e-mail ad-
                                             dresses and URLs.
                                            The font of e-mail addresses and URLs can
                                             be adjusted by using the ‘Email/URL’ button.
              Formats e-mail addresses  This button changes the font of the current
              and URLs                   text selection to a typewriter font.
                                        If no text is selected, the word next to the
                                         current cursor position is formatted with the
                                         typewriter font.
              Formats the abstract          In addition to applying the appropriate para-
                                             graph format, the word ‘Abstract’ is added at
                                             the beginning of the first paragraph.

              Formats the keywords          This button does not work if more than one
                                             paragraph is selected.
                                            The word ‘Keywords’ is added at the begin-
                                             ning of the paragraph if not yet present.


2.2   How to Format Headings

Button        Effect                       Description
              Formats a level 1 heading  If you want to create a heading without a
              (numbered section           number, e.g., ‘References’, simply place the
              heading)                    cursor at the beginning of the text and press
                                          the backspace key [←].
              Formats a level 2 heading  If you want to create a heading without a
              (numbered subsection        number, simply place the cursor at the be-
              heading)                    ginning of the text and press the backspace
                                          key [←].
              Formats a level 3 heading  If applied to selected text:
              (bold run-in heading)       The selection is formatted as bold run-in
                                          heading.
                                         If applied to a paragraph:
                                          The first sentence, i.e., up to the first period, is
                                          formatted in bold font style as run-in heading.
                                         If applied to an empty paragraph:
                                          Bold font style is applied to any text then
                                          typed in. Once you have finished the heading,
                                          you should press the ‘Normal Text’ button to
                                          reset the character style to normal text again.

4        Using the Microsoft Word Proceedings Paper Template


Button           Effect                       Description
                 Formats a level 4 heading  If applied to selected text:
                 (italic run-in heading)     The selection is formatted as italic run-in
                                             heading.
                                            If applied to a paragraph:
                                             The first sentence, i.e., up to the first period, is
                                             formatted in italic font style as run-in heading.
                                            If applied to an empty paragraph:
                                             Italic font style is applied to any text then
                                             typed in. Once you have finished the heading,
                                             you should press the ‘Normal Text’ button to
                                             reset the character style to normal text again.


2.3   How to Create Lists

Button           Effect                      Description
                 Creates an unnumbered        This button applies a complete itemization
                 list with bullet items/dash   scheme with multiple levels.
                 items on the 1st level       The only difference between the two buttons
                                               is that one starts with bullets and continues
                                               with dashes on the 2nd level, while the other
                                               starts with dashes and continues with bullets
                                               on the 2nd level.
                                              Use the ‘list level’ buttons to set the levels
                                               and indents for nested lists.
                                              Vertical space will only be added before and
                                               after a list. The spacing is adjusted automati-
                                               cally if you select a complete block of elements
                                               before clicking on one of the list buttons.
                 Creates a numbered list      Contains a numbering scheme with multiple
                 with Arabic numerals on       levels. The 2nd level uses alphabetic charac-
                 its 1st level                 ters, the 3rd level uses lower case Roman
                                               numerals, and so on.
                                              Use the ‘list level’ buttons to set the levels
                                               and indents of nested lists.
                                              Vertical space will only be added before and
                                               after a list. The spacing is adjusted automati-
                                               cally if you select a complete block of elements
                                               before clicking on one of the list buttons.
                 Restarts or continues a      Only works for numbered lists.
                 numbered list                If more than one paragraph is selected, the
                                               button only applies to the first paragraph.

                         Using the Microsoft Word Proceedings Paper Template                  5


              Increases the level of an    Only works for text that has already been
              existing numbered or          formatted with one of the ‘Bullet item,’ ‘Dash
              unnumbered list               item,’ or ‘Num item’ buttons before.
              (increases the               Please only use this button with nested lists.
              indentation)                 If you want to create, e.g., a numbered list
                                            with bulleted subitems, you should first select
                                            all items and click on the ‘Num item’ button.
                                            Then select the subitems and hit the ‘Dash
                                            item’ button. Finally, apply ‘List level up’ to
                                            the subitems. The indentation will be shifted
                                            to the next level and the dashes will be con-
                                            verted to bullets since bullets represent the
                                            second level of the ‘Dash item’ list template.
              Decreases the level of an    Only works for text that has already been
              existing numbered or          formatted with one of the ‘Bullet item,’ ‘Dash
              unnumbered list               item,’ or ‘Num item’ buttons and has been
              (decreases the                shifted to a higher level.
              indentation)                 Please only use this button with nested lists.


2.4   How to Format Text and Paragraphs

Button        Effect                      Description
              Formats normal text          Depending on the current selection, this but-
                                            ton either applies the default font or it applies
                                            the default paragraph format:
                                           If an entire paragraph (or nothing) is selected,
                                            and the underlying format is different from the
                                            standard paragraph format: The standard
                                            paragraph format is applied to the selection.
                                           If an entire paragraph (or nothing) is selected,
                                            and the underlying format is already the
                                            standard paragraph format: The standard
                                            character style is applied to the selection.
                                           If text is selected that does not follow the
                                            default character style: The standard charac-
                                            ter style is applied to the selection.
                                           If text is selected that already follows the
                                            default character style: The standard para-
                                            graph format is applied to the selection.
                                           If you want to apply the standard paragraph
                                            format and remove a nonstandard character
                                            style, simply click on the button twice.
                                           Please note that standard paragraphs are not
                                            indented after headings, captions, lists, etc., but
                                            they have a first-line indent in all other cases.

6        Using the Microsoft Word Proceedings Paper Template


Button           Effect                     Description
                 Inserts vertical space      This button adds 6 pt (2.1 mm) of vertical
                                              space before the selected paragraph.
                 Removes space before        This button clears any vertical space before
                 and after the current        and after the selected text.
                 selection                   If space remains after the button has been
                                              clicked, please check the preceding and/or the
                                              following paragraphs for their settings.
                 Inserts a footnote          This button inserts a footnote at the current
                                              cursor position.
                                             For remarks to the contribution title, the
                                              footnote character is automatically changed
                                              to a symbol (instead of a number).
                 Formats a reference entry  This command helps you format numbered
                                             reference lists.
                                            The hanging indent of the reference items is
                                             automatically adjusted based on the total
                                             number of references.
                                            If you prefer unnumbered references, simply
                                             place the cursor at the beginning of each ref-
                                             erence item and press the backspace key [←]
                                             to remove the number.


2.5   How to Format Special Elements of Your Paper

Button              Effect                    Description
                    Inserts an image from an  The image is always placed in an empty
                    external file              paragraph.
                                              If the cursor is not in an empty paragraph
                                               when clicking on this button, a new para-
                                               graph is added after the current one, and
                                               the image is inserted there.
                    Formats a figure caption  In addition to applying the appropriate
                                               paragraph format, ‘Fig. [X]’ is added at
                                               the beginning of the paragraph ([X] is an
                                               automatic counter that is updated whenev-
                                               er the document is opened).
                                              This macro does not work if more than
                                               one paragraph is selected.
                                              If the caption runs over multiple lines the
                                               paragraph alignment is automatically
                                               switched to justified.

                           Using the Microsoft Word Proceedings Paper Template                   7


Button            Effect                       Description
                  Formats a table caption       In addition to applying the appropriate
                                                 paragraph format, ‘Table [X]’ is added at
                                                 the beginning of the paragraph ([X] is an
                                                 automatic counter that is updated whenev-
                                                 er the document is opened).
                                                This macro does not work if more than
                                                 one paragraph is selected.
                                                If the caption runs over multiple lines, the
                                                 paragraph alignment is automatically
                                                 switched to justified.
                  Formats a displayed           Displayed equations are always centered
                  equation                       between the text margins.
                                                If you want to align the equal sign in mul-
                                                 tiline displays, please use the alignment
                                                 feature of the equation editor.
                  Adds an equation num-         This button only works if the selected
                  ber to a displayed equa-       paragraph was formatted with the ‘Equa-
                  tion                           tion’ button before.
                                                The automatic counter that is inserted in
                                                 the right margin is updated whenever the
                                                 document is opened.
                  Formats program list-         Please note that the paragraph format
                  ings and command               includes tabulators every 4 mm that can
                  sequences                      help you adjust the indentation of code
                                                 blocks.



2.6   How to Restore the Template Styles

Button         Effect                        Description
               Checks the template and        If the original template styles were altered or
               restores all predefined         are not available anymore, you can restore
               styles                          them by clicking this button. Individual for-
                                               matting will be retained.
                                              You should also use this button if clicking
                                               one of the formatting buttons in the ribbon
                                               causes an error.

8        Using the Microsoft Word Proceedings Paper Template


3      Frequently Asked Questions
I do not see the ‘Springer Proceedings Macros’ ribbon – what’s the problem?
If you do not see the ‘Springer Proceedings Macros’ ribbon described in this document,
it has probably been deactivated by your current macro security settings.
    To read more about the macro security in Microsoft Office and how they are con-
figured, please check the information available at https://support.microsoft.com/en-
us/office/enable-or-disable-macros-in-microsoft-365-files-12b036fd-d140-4e74-b45e-
16fed1a7e5c6.

Clicking a formatting button on the ‘Springer Proceedings Macros’ ribbon throws
an error.
The typical reason for this issue is that styles associated with the formatting buttons
are not available. You can automatically restore them by clicking the “restore styles”
button (see 2.6).

I have copied text from another document into the template, but it is not or not
fully adjusted to the Springer standard.
There are three possible reasons: First, only formatting styles that already existed in
your original document can be updated by the template. Second, only if those styles
were used in your original document, adjusting them can have a visible effect. Third,
please consider that individual modifications of certain styles are usually retained,
even if the original styles are overwritten by a new template. In all three cases, you
should simply re-apply the appropriate styles using the formatting button of the
‘Springer Proceedings Macros’ ribbon.

I have formatted a text element by clicking the respective button, but some of
the selected style’s properties were obviously not applied.
There might be a conflict between the underlying paragraph style and some individual
character and paragraph formatting. Most buttons in the ribbon change the underlying
style only and do not generally adjust individual formatting that might be present in
the selected text. Solution: First reset the text formatting by clicking the ‘Normal
Text’ button twice, then apply the desired style.

The automatic numbering of sections and subsections seems to be corrupted.
Please simply apply the H1 and H2 formats to the affected section headings or sub-
section headings once again to correct the numbering.

                          Using the Microsoft Word Proceedings Paper Template      9


I would like to use special characters in my text – how should I insert them?
Reformatting of running text, in which special characters such as Greek letters have
been entered via the keyboard, can cause these characters to disappear. In order to
avoid this problem, always insert special characters to your document from the menu
point Insert→Symbol. In the Symbol dialog box, select the required character.

                                                                    October 27, 2023
<!-- end extract -->

</details>

<details><summary>authinst.pdf</summary>

<!-- extract authinst.pdf acf79dc348988e901ad49bafa423b81efb62d4363026c3f0e7b295f20d8e05b5 -->
LATEX 2ε SVProc Document Class
                   Author Instructions
                           for
                     – Proceedings –

                       c 2016,
                            All rights reserved.

                                 July 22, 2016



Contents
1 Introduction                                                                    2

2 Step-by-Step Instructions                                                       2
  2.1 Initializing the Class . . . . . . . . . . . . . . . . . . . . . . . . .    3
  2.2 Required Packages . . . . . . . . . . . . . . . . . . . . . . . . . .       3
  2.3 The Contribution Header . . . . . . . . . . . . . . . . . . . . . .         3
  2.4 Fine-Tuning Your Text . . . . . . . . . . . . . . . . . . . . . . . .       4
  2.5 Fine-Tuning Mathematics . . . . . . . . . . . . . . . . . . . . . .         6
  2.6 Figures, Tables and Their Captions . . . . . . . . . . . . . . . . .        8
  2.7 References . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   10

3 Submitting your Manuscript                                                     12

Further Reading                                                                  12

Subject Index                                                                    13




                                        1

1     Introduction
The documentation in the Springer Nature SVProc tool package is not in-
tended to be a general introduction to LATEX 2ε or TEX. For this we refer you
to [1–3] in the section “Further Reading”.
Instead, the Springer Nature SVProc tool package has been set up for those
who are familiar with the basics of LATEX. The SVProc document class and
its special features were designed to facilitate the preparation of proceedings for
Springer Nature according to Springer Nature’s style requirements.
If in this tool package we refer to standard tools or packages that are not in-
stalled on your system, please consult the Comprehensive TEX Archive Network
(CTAN) at [4–6] in the section “Further Reading”.
The components of the SVProc tool package are:

    • The Springer Nature LATEX class svproc.cls (major version 1) and BiB-
      TeX styles spmpsci.bst, spphys.bst, spbasic.bst as well as the tem-
      plate with preset class options, packages and coding examples;
      Tip: Copy these files to your working directory, run LATEX 2ε and produce
      your own example *.dvi or *.pdf file; rename the template file as you see
      fit and use it for your own input.
    • Instructions with style and coding instructions specific to proceedings;
      Tip: Follow these instructions to set up the files, to typeset the text and
      to obtain a consistent formal style; use these pages as checklists before
      finally submitting the manuscript or print data.
    • The Reference Guide describing the SVProc features independent of any
      specific style requirements.
      Tip: Use it as a reference if you need to alter or enhance the default
      settings of the SVProc document class and the templates.

For volume editors only the SVProc tool package is enhanced by

    • the editor instructions for compiling multiple contributions into a single
      book.


2     Step-by-Step Instructions
The following sections give you detailed instructions on how to set up your files
and meet Springer Nature’s specific style and layout requirements. Please try
to adhere to these standards right from the start and use them as a checklist
before submitting the manuscript or print data.


                                        2

    2.1    Initializing the Class
                                                                                          Tip:
    To format a document for a proceedings volume enter                                   Use the pre-set
                                                                                          template
\documentclass{svproc}                                                                    author.tex

    at the beginning of your root file. This will set the text area to a \textwidth of
    122 mm or 28-1/8 pi and a \textheight of 193 mm or 45-5/6 pi plus a \headsep
    of 12 pt (space between the running head and text).
    N.B. Trim size (physical paper size) is 155 × 235 mm or 6 1/8 × 9 1/4 in.
    Please refer to Sect. 2.6 for “overwide” floating objects.
    For a description of all possible class options provided by SVProc see the
    “SVProc Class Options” section in the enclosed Reference Guide.


    2.2    Required Packages
    The following selection in the past has proved to be essential in preparing a fully
    formatted (i.e. ready-to-print) manuscript.
    Invoke the required packages with the command

\usepackage{}

     graphicx.sty           is a powerful tool for including, rotating, scaling and
                            sizing graphics files (preferably *.eps files)
     multicol.sty           balances out the columns on the last page of, for exam-
                            ple, your author index
     footmisc.sty           together with style option [bottom] places all footnotes
                            at the bottom of the page
    For a description of other useful packages and SVProc class options, special
    commands and environments tested with the SVProc document class see the
    Reference Guide.


    2.3    The Contribution Header
    To format the header of your contribution enter

\title{Title of Contribution}
\titlerunning{abbreviated title}      %   (for running head)
                                      %   also used for the TOC unless
                                      %   \toctitle is used
\author{Name of Author}
\authorrunning{abbreviated author list}  % (for running head)
\tocauthor{author list}           % for table of contents
... continued ...



                                             3

\institute{author’s address
          \email{I.Ekeland@princeton.edu}        %   optional, same for URL of homepage
} % end of address field
\maketitle

    immediately after the \begin{document} command - see also the author sample
    file of the package (authsamp.tex) for detailed and commented explanation.
    Normally the running heads are produced automatically by the \maketitle
    command using the contents of \title (for right hand or recto pages) and
    \author (on left hand or verso pages). If the result is too long for the page
    header (running head) the class will produce an error message and you will be
    asked to supply a shorter version. This is done using the syntax

\titlerunning{htexti}
\authorrunning{hfirst author et al.i}

    These commands must be entered before \maketitle.
    For a more detailed description of the relevant commands, see the global Refer-
    ence Guide.


    2.4     Fine-Tuning Your Text

    As a general rule, text, formulae, figures, and tables are typed using the standard
    LATEX 2ε commands. The standard sectioning commands of the article class are
    also used.
    Nevertheless, in the SVProc document class we have newly defined and en-
    hanced a few text mode commands (e.g. the \keywords command in the
    abstract environment) and more - please refer to the Reference Guide.
    Always use the LATEX commands \label and \ref for cross-referencing to chap-
    ters, sections, theorems, equations, figures, and tables. In contrast to any hard-
    coded references these soft-coded cross-references can automatically be con-
    verted to hyperlinks for any possible electronic version of your book.
    Abstracts. Each chapter or contribution should be preceded by an abstract (150–
    250 words) that summarizes the content. The abstract will appear online at
    www.SpringerLink.com and be available with unrestricted access. This allows
    unregistered users to read the abstract as a teaser for the complete chapter.
    Headings. In English texts all words of a heading have a leading capital letter
    except for articles (a, an, the), conjunctions and prepositions of up to four letters
    (e.g. on, of, at, to, by, and, or, but, from, with). If a heading needs more than
    one line please break the line at an appropriate place and position the binding
    word (conjunction, preposition, article, ...) at the beginning of the new line.
    It looks nicer if every heading is followed by at least a short passage of text in
    order to avoid simply listing headings of different levels.


                                             4

If the running heads at the tops of the pages do not fit into the space al-
located to them, a shorter version has to be specified with the commands
\authorrunning{} and \titlerunning{}.
If a different version of your contribution title is to be used for the table of
contents use the command \toctitle{htitle for table of contentsi}.
Emphasizing Text. Use the command \emph{} to emphasize (i.e. italicize) a
selection of individual words.
Theorem-Like Environments. For individual text structures such as theorems,
definitions, examples, etc., the SVProc document class provides numerous pre-
defined environments (numbered as well as unnumbered ) which conform with
the specific Springer Nature layout requirements. Sections 2.7 and 3.3 of the
Reference Guide give a complete list of the built-in environments as well as a
description of the new SVProc mechanism for defining your own environments.
Special Expressions. If a special, e.g. non-English, expression is used repeatedly,
please spell it consistently throughout the book. Latin terms, e.g. “in situ”,
should not be italicized.
Abbreviations. Please set abbreviations such as “e.g.”, “cf.”, “et al.” and “i.e.”
upright. Only abbreviations that can be found in a dictionary may be used
without definition. Particular terminology that is often abbreviated should be
defined on first usage.
Dashes. In Springer Nature books we differentiate between three different types
of dashes, which have to be coded individually:

  1. To produce a simple hyphen, used to connect or separate dependent parts
     of a word such as prefixes, or in compound adjectives, please enter a single
     keyboard hyphen without any space on either side (-).
  2. To produce an en-dash, enter two single hyphens with no space on either
     side to stand in place of “to” in ranges, as in “Fig. 3a–c” or “... in the range
     10–20 eV”, or to connect two names or words that are independent of each
     other, such as “... the electron–photon interaction”. However, double-
     barrelled names like Levi-Civita are connected with simple hyphens.
  3. To produce an em-dash—e.g. to denote an insertion within a sentence—
     please enter three hyphens without any spaces on either side (---).

Quotation Marks. Please use the following commands to create English-
language quotation marks: ‘word’ gives ‘word’ in the dvi file, and ‘‘word"
gives “word” in the output file.
Page Breaks. Please see to it that you always have at least two lines of the
same paragraph at the foot or head of a page. So-called “orphans” or “widows”
reduce the readability of your text.


                                         5

Cross-References Within Text. Please always give a \label where possible
and use \ref for cross-referencing. Such cross-references may then easily be
converted to hyperlinks in any electronic version of your book.
The \cite and \bibitem mechanism for bibliographic references is also oblig-
atory.
Cross-references to particular sections, figures, tables, equations and the like
should be written in full when they stand at the beginning of a sentence, but in
any other position within the text they should be abbreviated as follows:
 (Chapter) Chap./Chaps.       (Section) Sect./Sects.   (Figure) Fig./Figs.
 (Page) p./pp.                (Volume) Vol./Vols.
Exceptions:

  1. “Table” should always be written out in full—at the beginning of a sen-
     tence as well as within it, and please use “Tables” for the plural form.
  2. When referring to equations the abbreviations “Eq./Eqs.” may be used—
     but as a general it is sufficient to use the equation number set in parenthe-
     ses, e.g. (17). At the beginning of a sentence you should write “Equation
     (17)”.
  3. References are cited in the text simply as numbers in square brackets,
     e.g. [165], do not use the abbreviations “Ref./Refs.” in the middle of a
     sentence. Only at the beginning of a sentence should you write “Reference
     [165]”.

Spelling Checker. If possible, please use a computer program for verifying the
spelling of your text prior to submitting your manuscript. Depending on your
operating system you may choose from a number of freely available programs
designed for LATEX code. A list of such LATEX-aware spelling checkers can be
found at http://www.tex.ac.uk/cgi-bin/texfaq2html?label=spell


2.5    Fine-Tuning Mathematics
As a general rule, text, formulae, figures, and tables are typed using the standard
LATEX 2ε commands. The standard sectioning commands are also used.
Nevertheless, in the SVProc document class we have some newly defined and
enhanced math mode commands. Please refer to the Reference Guide.
Always give a \label where possible and use \ref for cross-referencing. Such
cross-references may then be converted to hyperlinks in any electronic version
of your book.
Please set mathematical expressions and formulae within the running text in
math mode, i.e. $...$, so that the desired spaces are set automatically. In text
mode please put a small space \, between a number and its unit.


                                        6

Displayed Formulae will automatically be centered.
Equation Arrays. In order to get a readable layout for your equation arrays we
recommend that you use the LATEX environment eqnarray. This will automati-
cally use optimal line spaces and line breaks. If an equation spans more than one
line place the equals sign at the beginning of the second (or subsequent) line(s);
binary operators such as +, −, ∗, etc. should also appear at the beginning of
the second or subsequent lines of an array, and the line should be indented to
the right of the equals sign in the line before.
If you want to sub-number individual lines of your equation array you may use
the style subeqnarray.sty. For a description see Sect. 3.1 in the Reference
Guide.
Please punctuate displayed equations in the same way as any other written
statement and insert \; before the punctuation to add a little extra space.
Multiplication. Where a multiplication sign is essential use the command \times
(×), not \cdot (·). The \cdot is reserved for vector dot products.
Vectors. Use the command \vec{v} to depict a vector. By default, vectors will
be set bold face upright.
To set vectors bold face italic – as is common in physics texts – use the class
option vecphys.
Tensors. Use the newly defined command \tens{A} to depict an ordinary
second-order tensor (without indices).
Chemical Symbols and Formulae should be set upright. Where a “–” is used to
combine parts of chemical compounds, please use an en-dash; see Sect. 2.4.
Computer Code. To display computer code in your book, we recommend the
use of the verbatim environment.
Abbreviations such as Ord, Var, Ker, const., etc. should be set upright.
Physical units (and their prefixes) should correspond to the SI standards and
be set upright. Always put a fixed space \, between a number and its unit,
and between elements of units. Both the “... 3 km s−1 ...” (note space between
different units; please do not use a middot) and “... 3 km/s ...” styles are
acceptable, but please settle for one choice and use it consistently. In headers
in tables please use the “v (m/s)” or “v (m s−1 )” styles, i.e. use parentheses,
not brackets. Please use “%” without a space, e.g. “100%”, and use the degree
sign without a space, e.g. “19◦ ”. For Celsius use “100◦ C”, i.e. no spaces.
Greek Letters. By default the SVProc document class depicts Greek letters as
italics because they are mostly used to symbolize variables. However, when used
as operators, abbreviations, physical units, etc., they should be set upright. For
example, when ∆ (\varDelta) is used to refer to an infinitesimal amount or µ
(\umu) is used to denote micro.



                                        7

All upper-case Greek letters have been defined in the document class in an
upright version. The fonts are taken from the TEX alphabet. Use the command
prefix \var... followed by the upper-case name of the Greek letter to obtain
an upright upper-case Greek letter.
A number of lower-case Greek letters have been defined in the document class
in an upright version: α, β, χ, δ, γ, µ, ν, π, τ. The letters are taken from
the PostScript Symbol font. Use the command prefix \u... with the lower-
case name of the Greek letter to set it upright. Please refer to Sect. 2.6 in the
Reference Guide.
Variables should be represented by a unique single character and always, i.e.
in math mode as well as in the text, be set in italics. If possible please use
\varepsilon for  and \varrho for ρ.
Exponential terms with long exponents or with exponents containing subscripts
or superscripts should be set as “exp(...)”.
Subscripts and superscripts should always appear upright (use \mathrm{ } in
math mode) when they are abbreviations. If you need to depict a vector, please
also use the syntax \vec{ }. The font size will automatically be adjusted.
The Differential d, exponential e and imaginary i should be set upright in
Springer Nature books. Use the newly defined commands \D, \E or \eul and
\I or \imag.
Fractions in displayed equations should be coded with \frac. When they appear
within exponents, running text or narrow tables, they should be set with a slash.
Otherwise the font size will be too small to be easily read.
Delimiters should be large enough to completely enclose their content – but no
larger. We recommend using dynamic LATEX input commands, e.g.\left[ or
\right}, \langle or \rangle, \left|, \right|, etc.


2.6    Figures, Tables and Their Captions

In general, text, formulae, figures and tables are typed using the standard
LATEX 2ε commands. The standard sectioning commands are also used.
Nevertheless, in the SVProc document class we have defined new commands
and environments, and in some cases, enhanced standard environments. Please
refer to the enclosed Reference Guide.
Always give a \label where possible and use \ref for cross-referencing. Such
cross-references may then be converted to hyperlinks in any possible electronic
version of your book.
Figures. Figures and their captions by default are set flushleft with the caption
placed beneath the figure.



                                       8

“Overwide” figures should be reduced to the normal page width, or if it improves
the readability, may protrude into the page margin by a maximum of 5 mm or
1 pica on each side.
Color Figures. Despite the fast technical progress in digital printing the repro-
duction of color figures is still very costly in the field of scientific publishing. In
general any colour figures will be converted into b/w figures or graytones for the
printed version of the book. Only upon explicit agreement will Springer Nature
reproduce color figures in the printed version of the book.
Digital Illustrations. Whenever possible illustrations (photos and drawings)
should be supplied in digital form – this will simplify production, provided a
few basic rules are followed.
For scanned line figures the minimum resolution in the final print size is 1200 dpi.
For scanned photos, 300 dpi in the final size is sufficient.
Image Processing. If illustrations are to appear in grayscale or black and white,
do not produce them in color. Color fields often convert to screens that are al-
most indistinguishable from one another. Instead of screens, whenever possible
please use cross-hatching, stippling, and other dot and line patterns to differ-
entiate among elements in an illustration. If screens must be used, they must
be between 15% and 60%. Screens must be differentiated from one another by
at least 15%. The lowest line weight is 0.5 pt in the final print size (approx.
0.15 mm).
Grids and details within the figures must be clearly readable and may not
overlap.
Lettering. To add lettering, it is best to use a sans serif font; Helvetica is
preferred. The font size should be approx. 2–3 mm (8–10 pt) in final print.
Avoid effects such as shading, outline letters, etc. Lettering should not be
added until after scanning, i.e. it should be added to the graphics file. Please
do not insert any figure legends or figure headings in your illustration file.
Figures should be in eps format with fonts embedded, without preview and with
the so-called bounding box adjusted to the actual content of the figure. Use the
standard LATEX “graphicx” package to include your graphics files. Authors using
pdfTEX should use the graphic formats: PNG, JPEG, or PDF for their figures.
Tables. By default, tables and their captions are justified. Please make sure
that every table is preceded by a caption.
The layout of your tables should not contain any vertical lines. The header
of the table should not contain any extra lines. “Overwide” tables should be
reduced to the normal page width, or, if this is not possible, should not exceed
the page width by more than 5 mm.
Captions. A caption should read easily. It follows regular text rules for abbrevi-
ation, hyphenation, capitalization, and punctuation , however, it does not have
end punctuation.


                                          9

Should a figure consist of several parts, please set the names of the parts in
bold face type inside the caption, e.g. Fig. 1 General explanation. a individual
description. b individual description.
Should you want to explain special line formats, etc. used in the figure, then
please set their description in italics, e.g. Fig. 1 In the upper edge the phe-
nomenon is illustrated (dashed line).


2.7    References

References may be cited in the text either by number (preferred) or by au-
thor/year. The reference list should ideally be sorted in alphabetical order –
even if reference numbers are used for the their citation in the text.
Please make sure that all references from the list are cited in the text. Those
not cited should be moved to a separate Further Reading section or chapter.
In mathematical texts references are often labelled as author-year acronyms.
In order to achieve this simply give an optional argument to the \bibitem
command. Always use \bibitem and \cite for cross-referencing.
When producing your bibliography please make sure that the data is complete
(name and initial of author, year of publication, book title, publisher’s name
and place, journal name, volume number, page numbers) and up to date (e.g.
edition number).
If there are several works by the same author, the following order should be
used:

  1. all works by the author alone, ordered chronologically by year of publica-
     tion
  2. all works by the author with a coauthor, ordered alphabetically by coau-
     thor
  3. all works by the author with several coauthors, ordered chronologically by
     year of publication.

Always use the standard abbreviation of a journal’s name according to the ISSN
List of Title Word Abbreviations, see http://www.issn.org/2-22661-LTWA-online.
php
The styling of references depends on the subject of your book:

   • The two recommended styles for references in books on Mathematical,
     Physical, Statistical and Computer Sciences are depicted in the reference
     section of the example pdf files [1–5] and [6–10]. If you use BiBTeX for
     generating your reference list please use one of the two Springer Nature
     styles spmpsci.bst or spphys.bst.


                                      10

   • Examples of the most commonly used reference style in books on Psychol-
     ogy, Social Sciences are depicted in the reference section of the example
     pdf files [11–15].
   • Examples for references in books on Humanities, Linguistics, Philosophy
     are depicted in the reference section of the example pdf files [16–20].

   • Examples of the basic Springer Nature style used in publications on a
     wide range of subjects such as Computer Science, Economics, Engineering,
     Geosciences, Life Sciences, Medicine, Biomedicine are depicted in the
     reference section of the example pdf files [21–25]. If you use BiBTeX
     for generating your reference list please use the Springer Nature style
     spbasic.bst.

For your own input follow the syntax of the corresponding style examples in the
pre-set template.                                                                     Tip:
                                                                                      Use the pre-set
Please make sure that, in the individual reference citations, the initials of names
                                                                                      templates
do not stand alone. Please connect them to their surname with the help of the
tilda ~ so that they will not be separated from each other when LATEX breaks
the line. The same applies to volume or page numbers.
For a description of SVProc enhancements to the bibliography environment
refer to the enclosed Reference Guide.




                                        11

3    Submitting your Manuscript
As soon as you have decided on the content and structure of your contribution
and have set up a representative portion of text, send this material including
figures for evaluation to the volume editor. Please check whether the source files
(i.e. *.tex, *.eps, *.cls, *.sty) are needed besides a printout.
Please direct any queries concerning the layout, LATEX coding, figures or the
contract side of your contribution to your contact person at Springer Nature.
He or she will be happy to respond directly or pass on your query to the expert
in charge.


Further Reading
 [1] Lamport L.: LATEX – A Document Preparation System. 2nd ed. Addison-
     Wesley, Reading, MA (1994)
 [2] Goossens M., Mittelbach F., Samarin A.: The LATEX Companion. Addison-
     Wesley, Reading, MA (1994)

 [3] Knuth D.E.: The TEX book. Addison-Wesley, Reading, MA (1986) and
     revised to cover TEX3 (1991)
 [4] TEX Users Group (TUG), http://www.tug.org

 [5] Deutschsprachige Anwendervereinigung TEX e.V. (DANTE), Heidelberg,
     Germany, http://www.dante.de
 [6] UK TEX Users’ Group (UK-TuG), http://uk.tug.org




                                       12

Subject Index
C                                               sub-numbering 7
                                             exponential e 8
class options 3                              exponential terms 8
computer code 7                              fractions 8
cross-referencing 6                          Greek letters
                                                lower-case 8
F                                               upper-case 8
                                             imaginary i 8
figures
                                             operators 7
     black and white 9
                                             physical units 7
     captions 8, 9
                                             punctuation 7
     color 9
                                             subscripts 8
     digital 9
                                             superscripts 8
     graphics files
                                             tensors 7
        fonts 9
                                             variables 8
        format 3, 9
                                             vectors 7
        including 3
        scaling 3                        R
     grids and details 9
     lettering 9                         references
     line weight 9                            data 10
     overwide 9                               numbering system   10
     positioning 8
     scanned 9                           S
floating objects 3
                                         spelling checker   6
L
                                         T
layout
    page breaks 5                     tables
    paper size 3                           captions 9
    text area 3                            header 9
    textheight 3                           layout 9
    textwidth 3                            overwide 9
                                      text mode
M                                          abbreviations 5
                                           abstracts 4
math mode 6                                dashes 5
    abbreviations 7                        emphasizing text 5
    chemical symbols and formulae   7      headings 4
    delimiters 8                           quotation marks 5
    differential d 8                       running heads 5
    displayed formulae 7                   special expressions 5
    equation arrays 7                 theorem-like environments 5


                                    13
<!-- end extract -->

</details>

<details><summary>authsamp.pdf</summary>

<!-- extract authsamp.pdf 5a5f5456ec1d331009af92a1c9bd4b843d8d380ff0d2148b3e2feff848588d6c -->
Hamiltonian Mechanics unter besonderer
    Berücksichtigung der höhereren Lehranstalten

    Ivar Ekeland1 , Roger Temam2 Jeffrey Dean, David Grove, Craig Chambers,
                          Kim B. Bruce, and Elsa Bertino
                  1
                      Princeton University, Princeton NJ 08544, USA,
                               I.Ekeland@princeton.edu,
           WWW home page: http://users/~iekeland/web/welcome.html
      2
        Université de Paris-Sud, Laboratoire d’Analyse Numérique, Bâtiment 425,
                              F-91405 Orsay Cedex, France


        Summary. The abstract should summarize the contents of the paper
        using at least 70 and at most 150 words. It will be set in 9-point font
        size and be inset 1.0 cm from the right and left margins. There will be
        two blank lines before and after the Abstract. . . .

        Keywords: computational geometry, graph theory, Hamilton cycles


1     Fixed-Period Problems: The Sublinear Case
With this chapter, the preliminaries are over, and we begin the search for periodic
solutions to Hamiltonian systems. All this will be done in the convex case; that
is, we shall study the boundary-value problem
                                      ẋ = JH 0 (t, x)
                                   x(0) = x(T )
with H(t, ·) a convex function of x, going to +∞ when kxk → ∞.

1.1     Autonomous Systems
In this section, we will consider the case when the Hamiltonian H(x) is au-
tonomous. For the sake of simplicity, we shall also assume that it is C 1 .
   We shall first consider the question of nontriviality, within the general frame-
work of (A∞ , B∞ )-subquadratic Hamiltonians. In the second subsection, we shall
look into the special case when H is (0, b∞ )-subquadratic, and we shall try to
derive additional information.

The General Case: Nontriviality. We assume that H is (A∞ , B∞ )-sub-
quadratic at infinity, for some constant symmetric matrices A∞ and B∞ , with
B∞ − A∞ positive definite. Set:
                  γ : = smallest eigenvalue of B∞ − A∞                               (1)
                                                        d
                  λ : = largest negative eigenvalue of J + A∞ .                      (2)
                                                        dt

2       Ivar Ekeland et al.

    Theorem 1 tells us that if λ + γ < 0, the boundary-value problem:

                                        ẋ = JH 0 (x)
                                                                                   (3)
                                     x(0) = x(T )

has at least one solution x, which is found by minimizing the dual action func-
tional:                      Z T                      
                                  1 −1
                                     Λo u, u + N ∗ (−u) dt
                                            
                     ψ(u) =                                                 (4)
                              o   2
on the range of Λ, which is a subspace R(Λ)2L with finite codimension. Here

                                                 1
                              N (x) := H(x) −      (A∞ x, x)                       (5)
                                                 2
is a convex function, and
                                 1
                      N (x) ≤      ((B∞ − A∞ ) x, x) + c ∀x .                      (6)
                                 2
Proposition 1. Assume H 0 (0) = 0 and H(0) = 0. Set:
                                                        −2
                               δ := lim inf 2N (x) kxk       .                     (7)
                                     x→0

    If γ < −λ < δ, the solution u is non-zero:

                                     x(t) 6= 0   ∀t .                              (8)

Proof. Condition (7) means that, for every δ 0 > δ, there is some ε > 0 such that

                                                   δ0    2
                              kxk ≤ ε ⇒ N (x) ≤       kxk .                        (9)
                                                   2
    It is an exercise in convex analysis, into which we shall not go, to show that
this implies that there is an η > 0 such that
                                                     1      2
                         f kxk ≤ η ⇒ N ∗ (y) ≤           kyk .                    (10)
                                                    2δ 0




Fig. 1. This is the caption of the figure displaying a white eagle and a white horse on
a snow field

                                                       Hamiltonian Mechanics       3

   Since u1 is a smooth function, we will have khu1 k∞ ≤ η for h small enough,
and inequality (10) will hold, yielding thereby:

                                 h2 1       2   h2 1      2
                      ψ(hu1 ) ≤        ku1 k2 +      ku1 k .                  (11)
                                  2 λ           2 δ0
   If we choose δ 0 close enough to δ, the quantity λ1 + δ10 will be negative, and
                                                            

we end up with
                         ψ(hu1 ) < 0    for h 6= 0 small .                    (12)
   On the other hand, we check directly that ψ(0) = 0. This shows that 0 cannot
be a minimizer of ψ, not even a local one. So u 6= 0 and u 6= Λ−1
                                                               o (0) = 0.    t
                                                                             u

Corollary 1. Assume H is C 2 and (a∞ , b∞ )-subquadratic at infinity. Let ξ1 ,
. . . , ξN be the equilibria, that is, the solutions of H 0 (ξ) = 0. Denote by ωk the
smallest eigenvalue of H 00 (ξk ), and set:

                             ω := Min {ω1 , . . . , ωk } .                      (13)

If:                                     
                          T           T     T
                             b∞ < −E − a∞ <    ω                                (14)
                          2π          2π    2π
then minimization of ψ yields a non-constant T -periodic solution x.

    We recall once more that by the integer part E[α] of α ∈ IR, we mean the
a ∈ ZZ such that a < α ≤ a + 1. For instance, if we take a∞ = 0, Corollary 2
tells us that x exists and is non-constant provided that:
                                   T           T
                                      b∞ < 1 <                                  (15)
                                   2π          2π
or                                            
                                         2π 2π
                                  T ∈      ,      .                             (16)
                                         ω b∞

Proof. The spectrum of Λ is 2π
                            T ZZ + a∞ . The largest negative eigenvalue λ is
given by 2π
         T ok + a∞ , where

                       2π               2π
                          ko + a∞ < 0 ≤    (ko + 1) + a∞ .                      (17)
                       T                T
Hence:                                   
                                       T
                               ko = E − a∞ .                                    (18)
                                       2π
      The condition γ < −λ < δ now becomes:
                                       2π
                       b∞ − a∞ < −        ko − a∞ < ω − a∞                      (19)
                                       T
which is precisely condition (14).                                                 t
                                                                                   u

4       Ivar Ekeland et al.

Lemma 1. Assume that H is C 2 on IR2n \{0} and that H 00 (x) is non-degenerate
for any x 6= 0. Then any local minimizer x
                                         e of ψ has minimal period T .

Proof. We know that x       e + ξ for some constant ξ ∈ IR2n , is a T -periodic
                      e, or x
solution of the Hamiltonian system:

                                        ẋ = JH 0 (x) .                          (20)

   There is no loss of generality in taking ξ = 0. So ψ(x) ≥ ψ(e      x) for all x
                                                                                  e in
some neighbourhood of x in W 1,2 IR/T ZZ; IR2n .
   But this index is precisely the index iT (e  x) of the T -periodic solution x
                                                                               e over
the interval (0, T ), as defined in Sect. 2.6. So

                                         iT (e
                                             x) = 0 .                            (21)

    Now if x
           e has a lower period, T /k say, we would have, by Corollary 31:

               iT (e            x) ≥ kiT /k (e
                   x) = ikT /k (e            x) + k − 1 ≥ k − 1 ≥ 1 .            (22)

    This would contradict (21), and thus cannot happen.                             t
                                                                                    u

Notes and Comments. The results in this section are a refined version of [1]; the
minimality result of Proposition 14 was the first of its kind.
    To understand the nontriviality conditions, such as the one in formula  (16),
one may think of a one-parameter family xT , T ∈ 2πω −1 , 2πb−1
                                                                    
                                                                 ∞    of periodic
solutions, xT (0) = xT (T ), with xT going away to infinity when T → 2πω −1 ,
which is the period of the linearized system at 0.


        Table 1. This is the example table taken out of The TEXbook, p. 246

                               Year          World population
                               8000 B.C.         5,000,000
                                 50 A.D.       200,000,000
                               1650 A.D.       500,000,000
                               1945 A.D.     2,300,000,000
                               1980 A.D.     4,400,000,000




Theorem 1 (Ghoussoub-Preiss). Assume H(t, x) is (0, ε)-subquadratic at
infinity for all ε > 0, and T -periodic in t

                                 H(t, ·)      is convex ∀t                       (23)

                              H(·, x)       is T −periodic ∀x                    (24)
                                                        −1
             H(t, x) ≥ n (kxk)             with n(s)s        → ∞ as s → ∞        (25)

                                                            Hamiltonian Mechanics     5

                                                    ε     2
                      ∀ε > 0 ,      ∃c : H(t, x) ≤    kxk + c .                   (26)
                                                    2
    Assume also that H is C 2 , and H 00 (t, x) is positive definite everywhere. Then
there is a sequence xk , k ∈ IN, of kT -periodic solutions of the system
                                      ẋ = JH 0 (t, x)                              (27)
such that, for every k ∈ IN, there is some po ∈ IN with:
                                 p ≥ po ⇒ xpk 6= xk .                               (28)
                                                                                      t
                                                                                      u
Example 1 (External forcing). Consider the system:
                                    ẋ = JH 0 (x) + f (t)                           (29)
where the Hamiltonian H is (0, b∞ )-subquadratic, and the forcing term is a
distribution on the circle:
                      d
                                  with F ∈ L2 IR/T ZZ; IR2n ,
                                                           
                f = F + fo                                             (30)
                     dt
                 RT
where fo := T −1 o f (t)dt. For instance,
                                        X
                                f (t) =   δk ξ ,                       (31)
                                             k∈IN

where δk is the Dirac mass at t = k and ξ ∈ IR2n is a constant, fits the pre-
scription. This means that the system ẋ = JH 0 (x) is being excited by a series
of identical shocks at interval T .
Definition 1. Let A∞ (t) and B∞ (t) be symmetric operators in IR2n , depending
continuously on t ∈ [0, T ], such that A∞ (t) ≤ B∞ (t) for all t.
    A Borelian function H : [0, T ] × IR2n → IR is called (A∞ , B∞ )-subquadratic
at infinity if there exists a function N (t, x) such that:
                                       1
                         H(t, x) =       (A∞ (t)x, x) + N (t, x)                    (32)
                                       2
                  ∀t ,   N (t, x)       is convex with respect to x                 (33)
                                                    −1
            N (t, x) ≥ n (kxk)     with n(s)s → +∞ as s → +∞                   (34)
                                         1
                  ∃c ∈ IR : H(t, x) ≤ (B∞ (t)x, x) + c ∀x .                    (35)
                                         2
    If A∞ (t) = a∞ I and B∞ (t) = b∞ I, with a∞ ≤ b∞ ∈ IR, we shall say that
                                                                             α
H is (a∞ , b∞ )-subquadratic at infinity. As an example, the function kxk , with
1 ≤ α < 2, is (0, ε)-subquadratic at infinity for every ε > 0. Similarly, the
Hamiltonian
                                       1      2      α
                             H(t, x) = k kkk + kxk                             (36)
                                       2
is (k, k + ε)-subquadratic for every ε > 0. Note that, if k < 0, it is not convex.

6       Ivar Ekeland et al.

Notes and Comments. The first results on subharmonics were obtained by Ra-
binowitz in [5], who showed the existence of infinitely many subharmonics both
in the subquadratic and superquadratic case, with suitable growth conditions
on H 0 . Again the duality approach enabled Clarke and Ekeland in [2] to treat
the same problem in the convex-subquadratic case, with growth conditions on
H only.
    Recently, Michalek and Tarantello (see [3] and [4]) have obtained lower bound
on the number of subharmonics of period kT , based on symmetry considerations
and on pinching estimates, as in Sect. 5.2 of this article.


References
1. Smith, T.F., Waterman, M.S.: Identification of common molecular subsequences. J.
   Mol. Biol. 147, 195?197 (1981). doi:10.1016/0022-2836(81)90087-5
2. May, P., Ehrlich, H.-C., Steinke, T.: ZIB structure prediction pipeline: composing a
   complex biological workflow through web services. In: Nagel, W.E., Walter, W.V.,
   Lehner, W. (eds.) Euro-Par 2006. LNCS, vol. 4128, pp. 1148?1158. Springer, Hei-
   delberg (2006). doi:10.1007/11823285 121
3. Foster, I., Kesselman, C.: The Grid: Blueprint for a New Computing Infrastruc-
   ture. Morgan Kaufmann, San Francisco (1999) Foster, I., Kesselman, C.: The Grid:
   Blueprint for a New Computing Infrastructure. Morgan Kaufmann, San Francisco
   (1999)
4. Czajkowski, K., Fitzgerald, S., Foster, I., Kesselman, C.: Grid information services
   for distributed resource sharing. In: 10th IEEE International Symposium on High
   Performance Distributed Computing, pp. 181?184. IEEE Press, New York (2001).
   doi:10.1109/HPDC.2001.945188
5. Foster, I., Kesselman, C., Nick, J., Tuecke, S.: The physiology of the grid: an
   open grid services architecture for distributed systems integration. Technical report,
   Global Grid Forum (2002)
6. National Center for Biotechnology Information. http://www.ncbi.nlm.nih.gov
<!-- end extract -->

</details>

<details><summary>conference/venue.txt</summary>

<!-- extract conference/venue.txt 8a0407f177034244adbeb6ad3164a4c17fe9726ae5044b262d6e3c2965591b9f -->
ICCNOVA 2027 author guidelines, checked 2026-12-16
https://nrcmec.org/ICCNOVA-2027/index.php (For Authors; Important Dates)
English PDF, 8–12 pages, using the Atlantis Press / Springer Nature template.
Title, abstract, keywords, methodology, results and references required.
Submit via METEOR with complete author/affiliation metadata; three or more reviewers.
Original unpublished manuscripts only; concurrent consideration elsewhere is excluded.
Similarity screening includes self-plagiarism. No numeric threshold published here.
Disclose funding sources and conflicts. At least one accepted-paper author must register and present.
Full papers: 15 Dec 2026, 23:59 IST; final revised papers: 25 Jan 2027, 23:59 IST after acceptance.
This page does not specify a blind-review policy, a LaTeX filename, or a class name.
<!-- end extract -->

</details>

<details><summary>editor/edinst.pdf</summary>

<!-- extract editor/edinst.pdf 096c36fe62f2f01ba19b76a18dd661d28208e9d1c4f14916906dbbaac60c565b -->
LATEX 2ε SVProc Document Class
                   Editor Instructions
                           for
                     – Proceedings –

                       c 2016,
                            All rights reserved.

                                 July 22, 2016



Contents
1 Introduction                                                                   2

2 Step-by-Step Instructions                                                      2
  2.1 Setting up a Root File for Your Book . . . . . . . . . . . . . . .         3
  2.2 Initializing the Class . . . . . . . . . . . . . . . . . . . . . . . . .   3
  2.3 Required Packages . . . . . . . . . . . . . . . . . . . . . . . . . .      3
  2.4 Structuring Commands . . . . . . . . . . . . . . . . . . . . . . .         4
  2.5 Compiling the Contributions . . . . . . . . . . . . . . . . . . . .        4
  2.6 Author Index . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     4

3 Submitting your Manuscript                                                     5




                                        1

1     Introduction
This editorial supplement gives advice on how to collect, edit and compile the
complete set of authors’ contributions for your planned book. It comes with the
SVProc tool package specific to – Proceedings –.
The components of the SVProc tool package (for editors) are:

    • The Springer Nature LATEX class svproc.cls (major version 1) and BiB-
      TeX styles spmpsci.bst, spphys.bst, spbasic.bst as well as the tem-
      plate with preset class options, packages and coding examples;
      Tip: Copy these files to your working directory, run LATEX 2ε and produce
      your own example *.dvi or *.pdf file; rename the template file as you see
      fit and use it for your own input.
    • Instructions with style and coding instructions specific to proceedings;
      Tip: Follow these instructions to set up the files, to typeset the text and
      to obtain a consistent formal style; use these pages as checklists before
      finally submitting the manuscript or print data.
    • The Reference Guide describing the SVProc features independent of any
      specific style requirements.
      Tip: Use it as a reference if you need to alter or enhance the default
      settings of the SVProc document class and the templates.

For volume editors only the SVProc tool package is enhanced by

    • the editor instructions for compiling multiple contributions into a single
      book.


2     Step-by-Step Instructions
Although we assume that you wish the layout of your book to reflect the in-
dividual work of the contributing authors we recommend that all authors of
your book use the same basic macros, styles, and sample input files for their
manuscript, i.e. the LATEX 2ε SVProc package. Please advise your authors
accordingly.
In contrast to our macro package for monographs the SVProc document class
provides a text layout specific to proceedings with

    • the names and affiliations of the contributing authors mentioned in the
      header of each contribution’s first page;
    • a front and back matter “reserved” for editorial contents, such as preface,
      organization pages, table of contents, and author index, etc.

For default settings, detailed instructions on stylistic and formal standards as
well as on the inclusion of figures we refer you also to the SVProc Author
Instructions.


                                        2

    2.1     Setting up a Root File for Your Book
    In order to compile all the contributions into a single book it will be necessary
    that you check the TEX file of each individual contribution.
    Assuming that the authors have used the Springer Nature template author.tex
    for their own input and thus have all used the same file structure, you must in
    the preamble of each of these TEX files

       • delete everything including the command \begin{document}. Any indi-
         vidual styles and definitions the author has used must be moved to your
         root file (see below)!

    At the end of each contribution file

       • delete the commands that format the index (\printindex) and delete
         \end{document}.

    Save each single contribution as an individual file.
    Set up a root file complete with all commands needed to invoke the class, the
    packages and the individual contributions with the \include{hfilenamei} com-
    mand.


    2.2     Initializing the Class
                                                                                          Tip:
    Enter                                                                                 Use the preset
                                                                                          template
\documentclass{svproc}                                                                    editor.tex
    at the beginning of your root file. This will set the text area to a \textwidth of
    122 mm or 28-1/8 pi and a \textheight of 193 mm or 45-5/6 pi plus a \headsep
    of 12 pt (space between the running head and text).
    N.B. Trim size (physical paper size) is 155 × 235 mm or 6 1/8 × 9 1/4 in.
    For a description of all possible class options provided by SVProc see the
    “SVProc Class Options” section in the enclosed Reference Guide.


    2.3     Required Packages
    The following selection in the past has proved to be essential in preparing a fully
    formatted (i.e. ready-to-print) manuscript.
    Invoke the required packages with the command

\usepackage{}

     graphicx.sty           is a powerful tool for including, rotating, scaling and
                            sizing graphics files (preferably *.eps files)
     multicol.sty           balances out the columns on the last page of, for exam-
                            ple, your author index
     footmisc.sty           together with style option [bottom] places all footnotes
                            at the bottom of the page

                                            3

  For a description of other useful packages and SVProc class options, special
  commands and environments tested with the SVProc document class see the
  Reference Guide.


  2.4     Structuring Commands

  Use the declarations
\frontmatter
\mainmatter
\backmatter

  in the root file to divide your manuscript into three parts: (1) the front matter
  for the preface, organization pages, etc., table of contents; (2) the main matter
  for the individual contributions; (3) the back matter for a possible author index,
  etc.


  2.5     Compiling the Contributions

  If you would like to see a preliminary version of your complete proceedings you
  may want to use this root file for the compilation of your book (see Sects.
  2.1–2.4, or adapt and use the sample root file editor.tex which comes with
  this package.)
  Insert the individual contribution files with the \include command and compile
  your root file.


  2.6     Author Index

  The Author Index is also generated at Springer Nature, but you can help us
  present the authors’ names in the correct way by submitting a list of authors.
  Please highlight complex family names, particles, or suffixes of author names; or
  differentiate between given name(s) and family name(s) - especially for authors
  who do not use the Western name order. It should be made quite clear, which
  part of the name is the given name and which is the family name. Please
  check that the names of the authors are written consistently throughout the
  proceedings volume. If one author has contributed to more than one paper, his
  or her name should be spelt and structured in an identical manner in all papers
  as well as in the Table of Contents and the Author Index.


  2.6.1   Generating the Author Index Yourself

  If you wish to generate the Author Index yourself please make sure that ‘\index’
  commands are placed in the header of each contribution between the \title
  and the \maketitle commands, e.g.:




                                          4

 \title{Hamiltonian Mechanics}
 \author{Alberto Di Battista\and Paulo Lazzarino Del Grosso}
 \index{Di Battista, Alberto}
 \index{Lazzarino Del Grosso, Paulo}
 \maketitle

    You will need in addition the \usepackage{makeidx} command and the com-
    mand \makeindex in your preamble. At the end of your input, please insert the
    command

\printautindex

    In order to sort the authors’ names alphabetically in the index you may use the
    MakeIndex program - please note that this is an external program and must be
    launched separately.
    Please check the output for any redundancy before submitting your manuscript
    files.


    3     Submitting your Manuscript
    As soon as you have finalized the content and structure of your book and have
    compiled all contributions, send us all the source files (text and figures), i.e.
    *.tex, (for images: *.eps, *.jpg, *.png, *.pdf), *.cls, *.sty, as well as the digitial
    output, i.e. *.dvi, *.ps, or *.pdf.
    Please direct any queries concerning your book project to your contact person
    at Springer Nature. He or she will be happy to respond directly or pass on your
    query to the expert in charge.




                                              5
<!-- end extract -->

</details>

<details><summary>editor/edsamp.pdf</summary>

<!-- extract editor/edsamp.pdf cc799741a34eb469811da2c85069be3d75985eb32ea0f161f240b58534105ae4 -->
Preface


This textbook is intended for use by students of physics, physical chemistry,
and theoretical chemistry. The reader is presumed to have a basic knowledge
of atomic and quantum physics at the level provided, for example, by the first
few chapters in our book The Physics of Atoms and Quanta. The student of
physics will find here material which should be included in the basic education
of every physicist. This book should furthermore allow students to acquire an
appreciation of the breadth and variety within the field of molecular physics and
its future as a fascinating area of research.




June 2016                                                        Walter Olthoff
                                                                 Program Chair
                                                                  ECOOP 2016

                            Organization


ECOOP 2016 is organized by the department of Computer Science, Univeristy
of Århus and AITO (association Internationa pour les Technologie Object) in
cooperation with ACM/SIGPLAN.


Executive Commitee
Conference Chair:              Ole Lehrmann Madsen (Århus University, DK)
Program Chair:                 Walter Olthoff (DFKI GmbH, Germany)
Organizing Chair:              Jørgen Lindskov Knudsen (Århus University,
                               DK)
Tutorials:                     Birger Møller-Pedersen
                               (Norwegian Computing Center, Norway)
Workshops:                     Eric Jul (University of Kopenhagen, Denmark)
Panels:                        Boris Magnusson (Lund University, Sweden)
Exhibition:                    Elmer Sandvad (Århus University, DK)
Demonstrations:                Kurt Nørdmark (Århus University, DK)


Program Commitee

Conference Chair:              Ole Lehrmann Madsen (Århus University, DK)
Program Chair:                 Walter Olthoff (DFKI GmbH, Germany)
Organizing Chair:              Jørgen Lindskov Knudsen (Århus University,
                               DK)
Tutorials:                     Birger Møller-Pedersen
                               (Norwegian Computing Center, Norway)
Workshops:                     Eric Jul (University of Kopenhagen, Denmark)
Panels:                        Boris Magnusson (Lund University, Sweden)
Exhibition:                    Elmer Sandvad (Århus University, DK)
Demonstrations:                Kurt Nørdmark (Århus University, DK)


Referees

V. Andreev                Braunschweig              P. Dingus
Bärwolff                 F.W. Büsser              H. Duhm
E. Barrelet               T. Carli                  J. Ebert
H.P. Beck                 A.B. Clegg                S. Eichenberger
G. Bernardi               G. Cozzika                R.J. Ellison
E. Binder                 S. Dagoret                Feltesse
P.C. Bosetti              Del Buono                 W. Flauger

                                                                  III

A. Fomenko              U. Krüger              V. Riech
G. Franke               J. Kurzhöfer           P. Robmann
J. Garvey               M.P.J. Landon           N. Sahlmann
M. Gennis               A. Lebedev              P. Schleper
L. Goerlich             Ch. Ley                 Schöning
P. Goritchev            F. Linsel               B. Schwab
H. Greif                H. Lohmand              A. Semenov
E.M. Hanlon             Martin                  G. Siegmon
R. Haydar               S. Masson               J.R. Smith
R.C.W. Henderso         K. Meier                M. Steenbock
P. Hill                 C.A. Meyer              U. Straumann
H. Hufnagel             S. Mikocki              C. Thiebaux
A. Jacholkowska         J.V. Morris             P. Van Esch
Johannsen               B. Naroska              from Yerevan Ph
S. Kasarian             Nguyen                  L.R. West
I.R. Kenyon             U. Obrock               G.-G. Winter
C. Kleinwort            G.D. Patel              T.P. Yiou
T. Köhler              Ch. Pichler             M. Zimmer
S.D. Kolya              S. Prell
P. Kostka               F. Raupach


Sponsoring Institutions

V. Meyer Inc., Reading, MA, USA
The Hofmann-International Company, San Louis Obispo, CA, USA
Kramer Industries, Heidelberg, Germany

                                                Contents


I     Hamiltonian Mechanics
Hamiltonian Mechanics unter besonderer Berücksichtigung der
höhereren Lehranstalten . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   3
    Ivar Ekeland, Roger Temam, Jeffrey Dean, David Grove, Craig
    Chambers, Kim B. Bruce, and Elisa Bertino


II      Theoretical Contributions
Hamiltonian Mechanics2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     11
  Ivar Ekeland and Roger Temam

Author Index . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     17

        Part I

Hamiltonian Mechanics


      Hamiltonian Mechanics unter besonderer
    Berücksichtigung der höhereren Lehranstalten

    Ivar Ekeland1 , Roger Temam2 Jeffrey Dean, David Grove, Craig Chambers,
                          Kim B. Bruce, and Elsa Bertino
                  1
                      Princeton University, Princeton NJ 08544, USA,
                               I.Ekeland@princeton.edu,
           WWW home page: http://users/~iekeland/web/welcome.html
      2
        Université de Paris-Sud, Laboratoire d’Analyse Numérique, Bâtiment 425,
                              F-91405 Orsay Cedex, France


        Abstract. The abstract should summarize the contents of the paper
        using at least 70 and at most 150 words. It will be set in 9-point font
        size and be inset 1.0 cm from the right and left margins. There will be
        two blank lines before and after the Abstract. . . .

        Keywords: computational geometry, graph theory, Hamilton cycles


1     Fixed-Period Problems: The Sublinear Case
With this chapter, the preliminaries are over, and we begin the search for periodic
solutions to Hamiltonian systems. All this will be done in the convex case; that
is, we shall study the boundary-value problem
                                      ẋ = JH 0 (t, x)
                                   x(0) = x(T )
with H(t, ·) a convex function of x, going to +∞ when kxk → ∞.

1.1     Autonomous Systems
In this section, we will consider the case when the Hamiltonian H(x) is au-
tonomous. For the sake of simplicity, we shall also assume that it is C 1 .
   We shall first consider the question of nontriviality, within the general frame-
work of (A∞ , B∞ )-subquadratic Hamiltonians. In the second subsection, we shall
look into the special case when H is (0, b∞ )-subquadratic, and we shall try to
derive additional information.

The General Case: Nontriviality. We assume that H is (A∞ , B∞ )-sub-
quadratic at infinity, for some constant symmetric matrices A∞ and B∞ , with
B∞ − A∞ positive definite. Set:
                  γ : = smallest eigenvalue of B∞ − A∞                               (1)
                                                        d
                  λ : = largest negative eigenvalue of J + A∞ .                      (2)
                                                        dt

4       Ivar Ekeland et al.

    Theorem 1 tells us that if λ + γ < 0, the boundary-value problem:

                                        ẋ = JH 0 (x)
                                                                                   (3)
                                     x(0) = x(T )

has at least one solution x, which is found by minimizing the dual action func-
tional:                      Z T                      
                                  1 −1
                                     Λo u, u + N ∗ (−u) dt
                                            
                     ψ(u) =                                                 (4)
                              o   2
on the range of Λ, which is a subspace R(Λ)2L with finite codimension. Here

                                                 1
                              N (x) := H(x) −      (A∞ x, x)                       (5)
                                                 2
is a convex function, and
                                 1
                      N (x) ≤      ((B∞ − A∞ ) x, x) + c ∀x .                      (6)
                                 2
Proposition 1. Assume H 0 (0) = 0 and H(0) = 0. Set:
                                                        −2
                               δ := lim inf 2N (x) kxk       .                     (7)
                                     x→0

    If γ < −λ < δ, the solution u is non-zero:

                                     x(t) 6= 0   ∀t .                              (8)

Proof. Condition (7) means that, for every δ 0 > δ, there is some ε > 0 such that

                                                   δ0    2
                              kxk ≤ ε ⇒ N (x) ≤       kxk .                        (9)
                                                   2
    It is an exercise in convex analysis, into which we shall not go, to show that
this implies that there is an η > 0 such that
                                                     1      2
                         f kxk ≤ η ⇒ N ∗ (y) ≤           kyk .                    (10)
                                                    2δ 0




Fig. 1. This is the caption of the figure displaying a white eagle and a white horse on
a snow field

                                                       Hamiltonian Mechanics       5

   Since u1 is a smooth function, we will have khu1 k∞ ≤ η for h small enough,
and inequality (10) will hold, yielding thereby:

                                 h2 1       2   h2 1      2
                      ψ(hu1 ) ≤        ku1 k2 +      ku1 k .                  (11)
                                  2 λ           2 δ0
   If we choose δ 0 close enough to δ, the quantity λ1 + δ10 will be negative, and
                                                            

we end up with
                         ψ(hu1 ) < 0    for h 6= 0 small .                    (12)
   On the other hand, we check directly that ψ(0) = 0. This shows that 0 cannot
be a minimizer of ψ, not even a local one. So u 6= 0 and u 6= Λ−1
                                                               o (0) = 0.    t
                                                                             u

Corollary 1. Assume H is C 2 and (a∞ , b∞ )-subquadratic at infinity. Let ξ1 ,
. . . , ξN be the equilibria, that is, the solutions of H 0 (ξ) = 0. Denote by ωk the
smallest eigenvalue of H 00 (ξk ), and set:

                             ω := Min {ω1 , . . . , ωk } .                      (13)

If:                                     
                          T           T     T
                             b∞ < −E − a∞ <    ω                                (14)
                          2π          2π    2π
then minimization of ψ yields a non-constant T -periodic solution x.

    We recall once more that by the integer part E[α] of α ∈ IR, we mean the
a ∈ ZZ such that a < α ≤ a + 1. For instance, if we take a∞ = 0, Corollary 2
tells us that x exists and is non-constant provided that:
                                   T           T
                                      b∞ < 1 <                                  (15)
                                   2π          2π
or                                            
                                         2π 2π
                                  T ∈      ,      .                             (16)
                                         ω b∞

Proof. The spectrum of Λ is 2π
                            T ZZ + a∞ . The largest negative eigenvalue λ is
given by 2π
         T ok + a∞ , where

                       2π               2π
                          ko + a∞ < 0 ≤    (ko + 1) + a∞ .                      (17)
                       T                T
Hence:                                   
                                       T
                               ko = E − a∞ .                                    (18)
                                       2π
      The condition γ < −λ < δ now becomes:
                                       2π
                       b∞ − a∞ < −        ko − a∞ < ω − a∞                      (19)
                                       T
which is precisely condition (14).                                                 t
                                                                                   u

6       Ivar Ekeland et al.

Lemma 1. Assume that H is C 2 on IR2n \{0} and that H 00 (x) is non-degenerate
for any x 6= 0. Then any local minimizer x
                                         e of ψ has minimal period T .

Proof. We know that x       e + ξ for some constant ξ ∈ IR2n , is a T -periodic
                      e, or x
solution of the Hamiltonian system:

                                        ẋ = JH 0 (x) .                          (20)

   There is no loss of generality in taking ξ = 0. So ψ(x) ≥ ψ(e      x) for all x
                                                                                  e in
some neighbourhood of x in W 1,2 IR/T ZZ; IR2n .
   But this index is precisely the index iT (e  x) of the T -periodic solution x
                                                                               e over
the interval (0, T ), as defined in Sect. 2.6. So

                                         iT (e
                                             x) = 0 .                            (21)

    Now if x
           e has a lower period, T /k say, we would have, by Corollary 31:

               iT (e            x) ≥ kiT /k (e
                   x) = ikT /k (e            x) + k − 1 ≥ k − 1 ≥ 1 .            (22)

    This would contradict (21), and thus cannot happen.                             t
                                                                                    u

Notes and Comments. The results in this section are a refined version of [1]; the
minimality result of Proposition 14 was the first of its kind.
    To understand the nontriviality conditions, such as the one in formula  (16),
one may think of a one-parameter family xT , T ∈ 2πω −1 , 2πb−1
                                                                    
                                                                 ∞    of periodic
solutions, xT (0) = xT (T ), with xT going away to infinity when T → 2πω −1 ,
which is the period of the linearized system at 0.


        Table 1. This is the example table taken out of The TEXbook, p. 246

                               Year          World population
                               8000 B.C.         5,000,000
                                 50 A.D.       200,000,000
                               1650 A.D.       500,000,000
                               1945 A.D.     2,300,000,000
                               1980 A.D.     4,400,000,000




Theorem 1 (Ghoussoub-Preiss). Assume H(t, x) is (0, ε)-subquadratic at
infinity for all ε > 0, and T -periodic in t

                                 H(t, ·)      is convex ∀t                       (23)

                              H(·, x)       is T −periodic ∀x                    (24)
                                                        −1
             H(t, x) ≥ n (kxk)             with n(s)s        → ∞ as s → ∞        (25)

                                                            Hamiltonian Mechanics     7

                                                    ε     2
                      ∀ε > 0 ,      ∃c : H(t, x) ≤    kxk + c .                   (26)
                                                    2
    Assume also that H is C 2 , and H 00 (t, x) is positive definite everywhere. Then
there is a sequence xk , k ∈ IN, of kT -periodic solutions of the system
                                      ẋ = JH 0 (t, x)                              (27)
such that, for every k ∈ IN, there is some po ∈ IN with:
                                 p ≥ po ⇒ xpk 6= xk .                               (28)
                                                                                      t
                                                                                      u
Example 1 (External forcing). Consider the system:
                                    ẋ = JH 0 (x) + f (t)                           (29)
where the Hamiltonian H is (0, b∞ )-subquadratic, and the forcing term is a
distribution on the circle:
                      d
                                  with F ∈ L2 IR/T ZZ; IR2n ,
                                                           
                f = F + fo                                             (30)
                     dt
                 RT
where fo := T −1 o f (t)dt. For instance,
                                        X
                                f (t) =   δk ξ ,                       (31)
                                             k∈IN

where δk is the Dirac mass at t = k and ξ ∈ IR2n is a constant, fits the pre-
scription. This means that the system ẋ = JH 0 (x) is being excited by a series
of identical shocks at interval T .
Definition 1. Let A∞ (t) and B∞ (t) be symmetric operators in IR2n , depending
continuously on t ∈ [0, T ], such that A∞ (t) ≤ B∞ (t) for all t.
    A Borelian function H : [0, T ] × IR2n → IR is called (A∞ , B∞ )-subquadratic
at infinity if there exists a function N (t, x) such that:
                                       1
                         H(t, x) =       (A∞ (t)x, x) + N (t, x)                    (32)
                                       2
                  ∀t ,   N (t, x)       is convex with respect to x                 (33)
                                                    −1
            N (t, x) ≥ n (kxk)     with n(s)s → +∞ as s → +∞                   (34)
                                         1
                  ∃c ∈ IR : H(t, x) ≤ (B∞ (t)x, x) + c ∀x .                    (35)
                                         2
    If A∞ (t) = a∞ I and B∞ (t) = b∞ I, with a∞ ≤ b∞ ∈ IR, we shall say that
                                                                             α
H is (a∞ , b∞ )-subquadratic at infinity. As an example, the function kxk , with
1 ≤ α < 2, is (0, ε)-subquadratic at infinity for every ε > 0. Similarly, the
Hamiltonian
                                       1      2      α
                             H(t, x) = k kkk + kxk                             (36)
                                       2
is (k, k + ε)-subquadratic for every ε > 0. Note that, if k < 0, it is not convex.

8       Ivar Ekeland et al.

Notes and Comments. The first results on subharmonics were obtained by Ra-
binowitz in [5], who showed the existence of infinitely many subharmonics both
in the subquadratic and superquadratic case, with suitable growth conditions
on H 0 . Again the duality approach enabled Clarke and Ekeland in [2] to treat
the same problem in the convex-subquadratic case, with growth conditions on
H only.
    Recently, Michalek and Tarantello (see [3] and [4]) have obtained lower bound
on the number of subharmonics of period kT , based on symmetry considerations
and on pinching estimates, as in Sect. 5.2 of this article.


References
1. Smith, T.F., Waterman, M.S.: Identification of common molecular subsequences. J.
   Mol. Biol. 147, 195?197 (1981). doi:10.1016/0022-2836(81)90087-5
2. May, P., Ehrlich, H.-C., Steinke, T.: ZIB structure prediction pipeline: composing a
   complex biological workflow through web services. In: Nagel, W.E., Walter, W.V.,
   Lehner, W. (eds.) Euro-Par 2006. LNCS, vol. 4128, pp. 1148?1158. Springer, Hei-
   delberg (2006). doi:10.1007/11823285 121
3. Foster, I., Kesselman, C.: The Grid: Blueprint for a New Computing Infrastructure.
   Morgan Kaufmann, San Francisco (1999)
4. Czajkowski, K., Fitzgerald, S., Foster, I., Kesselman, C.: Grid information services
   for distributed resource sharing. In: 10th IEEE International Symposium on High
   Performance Distributed Computing, pp. 181?184. IEEE Press, New York (2001).
   doi:10.1109/HPDC.2001.945188
5. Foster, I., Kesselman, C., Nick, J., Tuecke, S.: The physiology of the grid: an
   open grid services architecture for distributed systems integration. Technical report,
   Global Grid Forum (2002)
6. National Center for Biotechnology Information. http://www.ncbi.nlm.nih.gov

         Part II

Theoretical Contributions


                         Hamiltonian Mechanics2

                           Ivar Ekeland1 and Roger Temam2
                     1
                        Princeton University, Princeton NJ 08544, USA
      2
          Université de Paris-Sud, Laboratoire d’Analyse Numérique, Bâtiment 425,
                                F-91405 Orsay Cedex, France



          Abstract. The abstract should summarize the contents of the paper
          using at least 70 and at most 150 words. It will be set in 9-point font
          size and be inset 1.0 cm from the right and left margins. There will be
          two blank lines before and after the Abstract. . . .

          Keywords: graph transformations, convex geometry, lattice computa-
          tions, convex polygons, triangulations, discrete geometry


1     Fixed-Period Problems: The Sublinear Case

With this chapter, the preliminaries are over, and we begin the search for periodic
solutions to Hamiltonian systems. All this will be done in the convex case; that
is, we shall study the boundary-value problem

                                        ẋ = JH 0 (t, x)
                                     x(0) = x(T )

with H(t, ·) a convex function of x, going to +∞ when kxk → ∞.


1.1       Autonomous Systems

In this section, we will consider the case when the Hamiltonian H(x) is au-
tonomous. For the sake of simplicity, we shall also assume that it is C 1 .
   We shall first consider the question of nontriviality, within the general frame-
work of (A∞ , B∞ )-subquadratic Hamiltonians. In the second subsection, we shall
look into the special case when H is (0, b∞ )-subquadratic, and we shall try to
derive additional information.


The General Case: Nontriviality. We assume that H is (A∞ , B∞ )-sub-
quadratic at infinity, for some constant symmetric matrices A∞ and B∞ , with
B∞ − A∞ positive definite. Set:

                   γ : = smallest eigenvalue of B∞ − A∞                                (1)
                                                         d
                   λ : = largest negative eigenvalue of J + A∞ .                       (2)
                                                         dt

12       Ivar Ekeland and Roger Temam

     Theorem 21 tells us that if λ + γ < 0, the boundary-value problem:

                                      ẋ = JH 0 (x)
                                                                                   (3)
                                   x(0) = x(T )

has at least one solution x, which is found by minimizing the dual action func-
tional:                      Z T                      
                                  1 −1
                                     Λo u, u + N ∗ (−u) dt
                                            
                     ψ(u) =                                                 (4)
                              o   2
on the range of Λ, which is a subspace R(Λ)2L with finite codimension. Here

                                               1
                            N (x) := H(x) −      (A∞ x, x)                         (5)
                                               2
is a convex function, and
                                1
                      N (x) ≤     ((B∞ − A∞ ) x, x) + c ∀x .                       (6)
                                2
Proposition 1. Assume H 0 (0) = 0 and H(0) = 0. Set:
                                                      −2
                             δ := lim inf 2N (x) kxk       .                       (7)
                                   x→0

     If γ < −λ < δ, the solution u is non-zero:

                                   x(t) 6= 0   ∀t .                                (8)

Proof. Condition (7) means that, for every δ 0 > δ, there is some ε > 0 such that

                                                 δ0    2
                            kxk ≤ ε ⇒ N (x) ≤       kxk .                          (9)
                                                 2
    It is an exercise in convex analysis, into which we shall not go, to show that
this implies that there is an η > 0 such that
                                                   1      2
                         f kxk ≤ η ⇒ N ∗ (y) ≤         kyk .                      (10)
                                                  2δ 0




Fig. 1. This is the caption of the figure displaying a white eagle and a white horse on
a snow field

                                                      Hamiltonian Mechanics2      13

   Since u1 is a smooth function, we will have khu1 k∞ ≤ η for h small enough,
and inequality (10) will hold, yielding thereby:

                                 h2 1       2   h2 1      2
                      ψ(hu1 ) ≤        ku1 k2 +      ku1 k .                  (11)
                                  2 λ           2 δ0
   If we choose δ 0 close enough to δ, the quantity λ1 + δ10 will be negative, and
                                                            

we end up with
                         ψ(hu1 ) < 0    for h 6= 0 small .                    (12)
   On the other hand, we check directly that ψ(0) = 0. This shows that 0 cannot
be a minimizer of ψ, not even a local one. So u 6= 0 and u 6= Λ−1
                                                               o (0) = 0.    t
                                                                             u

Corollary 1. Assume H is C 2 and (a∞ , b∞ )-subquadratic at infinity. Let ξ1 ,
. . . , ξN be the equilibria, that is, the solutions of H 0 (ξ) = 0. Denote by ωk the
smallest eigenvalue of H 00 (ξk ), and set:

                             ω := Min {ω1 , . . . , ωk } .                      (13)

If:                                     
                          T           T     T
                             b∞ < −E − a∞ <    ω                                (14)
                          2π          2π    2π
then minimization of ψ yields a non-constant T -periodic solution x.

    We recall once more that by the integer part E[α] of α ∈ IR, we mean the
a ∈ ZZ such that a < α ≤ a + 1. For instance, if we take a∞ = 0, Corollary 2
tells us that x exists and is non-constant provided that:
                                   T           T
                                      b∞ < 1 <                                  (15)
                                   2π          2π
or                                            
                                         2π 2π
                                  T ∈      ,      .                             (16)
                                         ω b∞

Proof. The spectrum of Λ is 2π
                            T ZZ + a∞ . The largest negative eigenvalue λ is
given by 2π
         T ok + a∞ , where

                       2π               2π
                          ko + a∞ < 0 ≤    (ko + 1) + a∞ .                      (17)
                       T                T
Hence:                                   
                                       T
                               ko = E − a∞ .                                    (18)
                                       2π
      The condition γ < −λ < δ now becomes:
                                       2π
                       b∞ − a∞ < −        ko − a∞ < ω − a∞                      (19)
                                       T
which is precisely condition (14).                                                 t
                                                                                   u

14       Ivar Ekeland and Roger Temam

Lemma 1. Assume that H is C 2 on IR2n \{0} and that H 00 (x) is non-degenerate
for any x 6= 0. Then any local minimizer x
                                         e of ψ has minimal period T .

Proof. We know that x       e + ξ for some constant ξ ∈ IR2n , is a T -periodic
                      e, or x
solution of the Hamiltonian system:

                                    ẋ = JH 0 (x) .                              (20)

   There is no loss of generality in taking ξ = 0. So ψ(x) ≥ ψ(e      x) for all x
                                                                                  e in
some neighbourhood of x in W 1,2 IR/T ZZ; IR2n .
   But this index is precisely the index iT (e  x) of the T -periodic solution x
                                                                               e over
the interval (0, T ), as defined in Sect. 2.6. So

                                     iT (e
                                         x) = 0 .                                (21)

     Now if x
            e has a lower period, T /k say, we would have, by Corollary 31:

                iT (e            x) ≥ kiT /k (e
                    x) = ikT /k (e            x) + k − 1 ≥ k − 1 ≥ 1 .           (22)

     This would contradict (21), and thus cannot happen.                            t
                                                                                    u

Notes and Comments. The results in this section are a refined version of 1982;
the minimality result of Proposition 14 was the first of its kind.
    To understand the nontriviality conditions, such as the one in formula   (16),
one may think of a one-parameter family xT , T ∈ 2πω −1 , 2πb−1
                                                                     
                                                                   ∞   of periodic
solutions, xT (0) = xT (T ), with xT going away to infinity when T → 2πω −1 ,
which is the period of the linearized system at 0.


         Table 1. This is the example table taken out of The TEXbook, p. 246

                            Year          World population
                            8000 B.C.         5,000,000
                              50 A.D.       200,000,000
                            1650 A.D.       500,000,000
                            1945 A.D.     2,300,000,000
                            1980 A.D.     4,400,000,000




Theorem 1 (Ghoussoub-Preiss). Assume H(t, x) is (0, ε)-subquadratic at
infinity for all ε > 0, and T -periodic in t

                              H(t, ·)      is convex ∀t                          (23)

                          H(·, x)        is T −periodic ∀x                       (24)
                                                    −1
              H(t, x) ≥ n (kxk)         with n(s)s       → ∞ as s → ∞            (25)

                                                            Hamiltonian Mechanics2    15

                                                    ε     2
                      ∀ε > 0 ,      ∃c : H(t, x) ≤    kxk + c .                   (26)
                                                    2
    Assume also that H is C 2 , and H 00 (t, x) is positive definite everywhere. Then
there is a sequence xk , k ∈ IN, of kT -periodic solutions of the system
                                      ẋ = JH 0 (t, x)                               (27)
such that, for every k ∈ IN, there is some po ∈ IN with:
                                 p ≥ po ⇒ xpk 6= xk .                                (28)
                                                                                       t
                                                                                       u
Example 1 (External forcing). Consider the system:
                                    ẋ = JH 0 (x) + f (t)                            (29)
where the Hamiltonian H is (0, b∞ )-subquadratic, and the forcing term is a
distribution on the circle:
                      d
                                  with F ∈ L2 IR/T ZZ; IR2n ,
                                                           
                f = F + fo                                             (30)
                     dt
                 RT
where fo := T −1 o f (t)dt. For instance,
                                        X
                                f (t) =   δk ξ ,                       (31)
                                             k∈IN

where δk is the Dirac mass at t = k and ξ ∈ IR2n is a constant, fits the pre-
scription. This means that the system ẋ = JH 0 (x) is being excited by a series
of identical shocks at interval T .
Definition 1. Let A∞ (t) and B∞ (t) be symmetric operators in IR2n , depending
continuously on t ∈ [0, T ], such that A∞ (t) ≤ B∞ (t) for all t.
    A Borelian function H : [0, T ] × IR2n → IR is called (A∞ , B∞ )-subquadratic
at infinity if there exists a function N (t, x) such that:
                                       1
                         H(t, x) =       (A∞ (t)x, x) + N (t, x)                     (32)
                                       2
                  ∀t ,   N (t, x)       is convex with respect to x                  (33)
                                                    −1
            N (t, x) ≥ n (kxk)     with n(s)s → +∞ as s → +∞                   (34)
                                         1
                  ∃c ∈ IR : H(t, x) ≤ (B∞ (t)x, x) + c ∀x .                    (35)
                                         2
    If A∞ (t) = a∞ I and B∞ (t) = b∞ I, with a∞ ≤ b∞ ∈ IR, we shall say that
                                                                             α
H is (a∞ , b∞ )-subquadratic at infinity. As an example, the function kxk , with
1 ≤ α < 2, is (0, ε)-subquadratic at infinity for every ε > 0. Similarly, the
Hamiltonian
                                       1      2      α
                             H(t, x) = k kkk + kxk                             (36)
                                       2
is (k, k + ε)-subquadratic for every ε > 0. Note that, if k < 0, it is not convex.

16      Ivar Ekeland and Roger Temam

Notes and Comments. The first results on subharmonics were obtained by Rabi-
nowitz in 1988, who showed the existence of infinitely many subharmonics both
in the subquadratic and superquadratic case, with suitable growth conditions
on H 0 . Again the duality approach enabled Clarke and Ekeland in 1978 to treat
the same problem in the convex-subquadratic case, with growth conditions on
H only.
    Recently, Michalek and Tarantello (see Michalek, R., Tarantello, G. 1988
and Tarantello, G. (to appear)) have obtained lower bound on the number of
subharmonics of period kT , based on symmetry considerations and on pinching
estimates, as in Sect. 5.2 of this article.


References
Smith, T.F., Waterman, M.S.: Identification of common molecular subsequences. J.
   Mol. Biol. 147, 195?197 (1981). doi:10.1016/0022-2836(81)90087-5
May, P., Ehrlich, H.-C., Steinke, T.: ZIB structure prediction pipeline: composing a
   complex biological workflow through web services. In: Nagel, W.E., Walter, W.V.,
   Lehner, W. (eds.) Euro-Par 2006. LNCS, vol. 4128, pp. 1148?1158. Springer, Hei-
   delberg (2006). doi:10.1007/11823285 121
May, P., Ehrlich, H.-C., Steinke, T.: ZIB structure prediction pipeline: composing a
   complex biological workflow through web services. In: Nagel, W.E., Walter, W.V.,
   Lehner, W. (eds.) Euro-Par 2006. LNCS, vol. 4128, pp. 1148?1158. Springer, Hei-
   delberg (2006). doi:10.1007/11823285 121
Czajkowski, K., Fitzgerald, S., Foster, I., Kesselman, C.: Grid information services
   for distributed resource sharing. In: 10th IEEE International Symposium on High
   Performance Distributed Computing, pp. 181?184. IEEE Press, New York (2001).
   doi:10.1109/HPDC.2001.945188
Foster, I., Kesselman, C., Nick, J., Tuecke, S.: The physiology of the grid: an open grid
   services architecture for distributed systems integration. Technical report, Global
   Grid Forum (2002)
National Center for Biotechnology Information. http://www.ncbi.nlm.nih.gov

                     Author Index


Bertino, E., 3             Grove, D., 3

Chambers, C., 3
                           Kim, B., 3
Dean, J., 3

Ekeland, I., 3, 11         Temam, R., 3, 11
<!-- end extract -->

</details>

<details><summary>ftpinfo.txt</summary>

<!-- extract ftpinfo.txt 383325a23b84e491d183db9d728115bd8e8c62a3be581d282b467d018eaad31a -->
Hints for transfer of the files in this directory:
==================================================
When copying these files to your own computer via ftp please make sure
you transfer the following formats in

binary mode
-----------
*.dvi
*.eps
*.pdf
*.ps

ascii mode
----------
*.cls
*.ist
*.sty
*.tex
*.bst
*.txt

If you have problems or further questions with respect to the file
transfer please contact:

Frank Holzwarth      frank.holzwarth@springer.com
<!-- end extract -->

</details>

<details><summary>history.txt</summary>

<!-- extract history.txt 336ebfbf05ef67060becf63714c9073bcb94d0db4c9adabb90994e16b55c889b -->
Version history for the SVProc LaTeX2e class

date      filename   version  action/reason/acknowledgements
-----------------------------------------------------------------
26.01.16  history.txt         introducing this file

26.01.16  svproc.cls    1.0   first experimental version of the document
                              class SVProc for proceedings volumes

22.07.16  svproc.cls    1.5   initial rollout of the integrated document class
                              SVProc for Springer Nature proceedings volumes
<!-- end extract -->

</details>

<details><summary>quickstart.pdf</summary>

<!-- extract quickstart.pdf 0fafe6ae7d16a28c07280e67903164e70cd40add84a83d2d7627564733b93f94 -->
1     Quick Start – SVProc

    1.1    Initializing the Class
                                                                                         Tip:
    To format a document for a proceedings volume enter                                  Use the pre-set
                                                                                         templates
\documentclass{svproc}

    at the beginning of your root file. This will set the text area to a \textwidth of
    122 mm or 28-1/8 pi and a \textheight of 193 mm or 45-5/6 pi plus a \headsep
    of 12 pt (space between the running head and text).
    N.B. Trim size (physical paper size) is 155 × 235 mm or 6 1/8 × 9 1/4 in.
    For a description of all possible class options provided by SVProc see the
    “SVProc Class Options” section in the enclosed Reference Guide.


    1.2    Required Packages

    The following selection has proved to be essential in preparing a manuscript in
    the Springer Nature proceedings layout.
    Invoke the required packages with the command

\usepackage{}

     graphicx.sty           is a powerful tool for including, rotating, scaling and
                            sizing graphics files (preferably *.eps files)
     multicol.sty           balances out the columns on the last page of, for exam-
                            ple, your author index
     footmisc.sty           together with style option [bottom] places all footnotes
                            at the bottom of the page
    For a description of other useful packages and SVProc class options, special
    commands and environments tested with the SVProc document class see the
    Reference Guide.
    For a detailed description of how to fine-tune your text, mathematics, and ref-
    erences, of how to process your illustrations, and of how to set up your tables,
    see the enclosed SVProc Author Instructions.




                                            1
<!-- end extract -->

</details>

<details><summary>readme.txt</summary>

<!-- extract readme.txt 2a283747992a443c90251f585e81dea1857e8bde0605caf5f9d8e18c6e12fd15 -->
This directory holds the 8 components of the SVProc tool package:

(1) a subdirectory "styles" with
- the document class "svproc.cls",
- the Springer Nature MakeIndex style file "svind.ist"
- style file "svindd.ist", same as above - German version
- additional packages "required" by the SVProc-class
  (just in case they are missing from your installation):
  aliascnt.sty (part of the Oberdiek bundle)
  remreset.sty (by David Carlisle, needed bei 'aliascnt.sty')
Caveat Author: don't overwrite your actual versions of these
packages if they are already installed on your system

- a sub(sub)directory "bibtex" containing BibTeX styles

(2) a subdirectory "templates" with
- the sample text file "author.tex",
- the sample figure file "figure.eps" or "figure.pdf"
with preset class options, packages and coding examples;

Tip: Copy all these files to your working directory, run LaTeX
and produce your own example *.dvi or *.pdf file; rename the template
files as you see fit and use them for your own input.

(3) the pdf file "quickstart.pdf" with "essentials" for
an easy implementation of the "svproc" package

(4) the pdf file "authinst.pdf" with style and
coding instructions specific to -- Proceedings --

Tip: Follow these instructions to set up your files, to type in your
text and to obtain a consistent formal style; use these pages as
checklists before you submit your ready-to-print manuscript.

(5) the pdf file "refguide.pdf" describing the
SVProc document class features independent of any specific style
requirements.

Tip: Use it as a reference if you need to alter or enhance the
default settings of the SVProc document class and/or the templates.

(6) the pdf file "authsamp.pdf" as an example of a "contribution"

(7) a subdirectory "editor" containing

    - the sample root file "editor.tex"
      with preset class options, packages and coding examples;

Tip: Copy this file to your working directory,
run LaTeX on "editor.tex" and produce your own example file;
rename the template files as you see fit and
use them for your own input.

    - the pdf file "edsamp.pdf" as an example of a "complete book"

    - the pdf file "edinst.pdf" with step-by-step
      instructions for compiling all contributions to a single book.

(8) a file "history.txt" with version history
<!-- end extract -->

</details>

<details><summary>refguide.pdf</summary>

<!-- extract refguide.pdf ee56763aa782417bbfac635a7b85125bb3de88d4c31d54797ea95596ee01338d -->
LATEX2e SVProc Document Class Version 1.x
            Reference Guide for
                Proceedings

                     c 2016,
                          All rights reserved.

                               July 22, 2016



Contents
1 Introduction                                                              2

2 SVProc Class Features – Contribution-wise                                  3
  2.1 Initializing the SVProc Class . . . . . . . . . . . . . . . . . . .    3
  2.2 SVProc Class Options . . . . . . . . . . . . . . . . . . . . . . .     3
  2.3 Required and Recommended Packages . . . . . . . . . . . . . . .        5
  2.4 SVProc Commands and Environments in Text Mode . . . . . .              7
  2.5 SVProc Commands in Math Mode . . . . . . . . . . . . . . . .           8
  2.6 SVProc Theorem-Like Environments . . . . . . . . . . . . . . .         9

3 SVProc Class Features – Book-wise                                         11

References                                                                  13




                                      1

1     Introduction
This reference guide gives a detailed description of the LATEX 2ε SVProc doc-
ument class Version 1.x and its special features designed to facilitate the prepa-
ration of scientific books for Springer. It always comes as part of the SVProc
tool package and should not be used on its own.
The components of the SVProc tool package are:

    • The Springer Nature LATEX class SVProc.cls, MakeIndex styles svind.ist,
      svindd.ist, BibTeX styles spmpsci.bst, spphys.bst, spbasic.bst as
      well as the templates with preset class options, packages and coding ex-
      amples;
      Tip: Copy all these files to your working directory, run LATEX 2ε , BibTeX
      and MakeIndex—as is applicable—and and produce your own example
      output file; rename the template files as you see fit and use them for your
      own input.
    • Author Instructions with style and coding instructions.
      Tip: Follow these instructions to set up your files, to type in your text and
      to obtain a consistent formal style in accordance with Springer Nature’s
      layout specifications; use these pages as checklists before you submit your
      manuscript data.
    • The Reference Guide describing SVProc features with regards to their
      functionality.
      Tip: Use it as a reference if you need to alter or enhance the default
      settings of the SVProc document class and/or the templates.

For editors only the SVProc tool package is enhanced by

    • the Editor Instructions for compiling multiple contributions to a mutual
      book.

The documentation in the Springer Nature SVProc tool package is not in-
tended to be a general introduction to LATEX 2ε or TEX. For this we refer you
to [1–3].
Should we refer in this tool package to standard tools or packages that are
not installed on your system, please consult the Comprehensive TEX Archive
Network (CTAN) at [4–6].
SVProc was derived from the LATEX 2ε article document class. Should you
encounter any problems or bugs in the SVProc document class please contact
texhelp@springer.com.


                                        2

    The main differences from the standard article class are the presence of

        • multiple Springer Nature class options,
        • a number of newly built-in environments for individual text structures like
          theorems, exercises, lemmas, proofs, etc.,
        • enhanced environments for the layout of figures and captions, and

        • new declarations, commands and useful enhancements of standard envi-
          ronments to facilitate your math and text input and to ensure their output
          conforms with Springer Nature layout standards.

    Nevertheless, text, formulae, figures, and tables are typed using the standard
    LATEX 2ε commands. The standard sectioning commands are also used.
    Always give a \label where possible and use \ref for cross-referencing. Such
    cross-references may then be converted to hyperlinks in any electronic version
    of your book.
    The \cite and \bibitem mechanism for bibliographic references is also oblig-
    atory.


    2     SVProc Class Features – Contribution-wise

    2.1    Initializing the SVProc Class

    To use the document class, enter

\documentclass [hoptionsi] {svproc}

    at the beginning of your input.


    2.2    SVProc Class Options

    Choose from the following list of class options if you need to alter the default
    layout settings of the Springer Nature SVProc document class. Please note
    that the optional features should only be chosen if instructed so by the editor
    of your book.




                                            3

Page Style

 default             twoside, single-spaced output, contributions starting always
                     on a recto page
 norunningheads      suppresses any headers and footers


Body Font Size

 default          10 pt
 11pt, 12pt       are ignored


Language for Fixed LATEX Texts

In the SVProc class we have changed a few standard LATEX texts (e.g. Figure
to Fig. in figure captions) and assigned names to newly defined theorem-like
environments so that they conform with Springer Nature style requirements.
 default          English
 deutsch          translates fixed LATEX texts into their German equivalent
 francais         same as above for French


Equations Style

 default          centered layout, vectors boldface (math style)
 vecphys          produces boldface italic vectors (physics style)
                  when \vec-command is used
 vecarrow         depicts vectors with an arrow above when \vec-command
                  is used


Numbering and Layout of Headings

 default          all section headings down to subsubsection level are num-
                  bered, second and subsequent lines in a multiline numbered
                  heading are indented; Paragraph and Subparagraph head-
                  ings are displayed but not numbered; figures, tables and
                  equations are numbered chapterwise, individual theorem-
                  like environments are counted consecutively throughout the
                  book.


Numbering and Counting of Built-in Theorem-Like Environments

 default                each built-in theorem-like environment gets its own
                        counter without any chapter or section prefix and is
                        reset for each unnumbered contribution.

                                       4

 envcountsect          each built-in environment gets its own counter and
                       is numbered sectionwise
 envcountsame          all built-in environments follow a single counter
                       without any chapter or section prefix, and are
                       counted consecutively throughout the book
N.B.1 When the option envcountsame is combined with the options envcount-
resetchap or envcountresetsect all predefined Springer Nature environments get
the same counter; but the counter is reset for each chapter or section.
N.B.2 When the option envcountsame is combined with the options envcountchap
or envcountsect all predefined Springer Nature environments get a common
counter with a chapter or section prefix; but the counter is reset for each chap-
ter or section.
N.B.3 We have designed a new easy-to-use mechanism to define your own en-
vironments, see Sect. 2.6.
N.B.4 Be careful not to use layout options that contradict the parameter of the
selected environment option and vice versa.                                         Warning !


References

 default            the list of references is set as an unnumbered section at
                    the end of your contribution, with automatically correct
                    running heads and an entry in the table of contents. The
                    list itself is set in small print and numbered with ordinal
                    numbers.
 oribibl            use the Springer Nature class option only if you want to
                    set reference numbers in square brackets without automatic
                    TOC entry etc., as is the case in the original LATEX bibliog-
                    raphy environment. But please note that most page layout
                    features are nevertheless adjusted to Springer Nature re-
                    quirements. (Please check usage of this option with your
                    editor.)


2.3    Required and Recommended Packages

SVProc document class has been tested with a number of Standard LATEX
tools. Below we list and comment on a selection of recommended packages for
preparing fully formatted book manuscripts for Springer Verlag. If not installed
on your system, the source of all standard LATEX tools and packages is the
Comprehensive TEX Archive Network (CTAN) at [4–6].




                                       5

 type1cm.sty       The type1cm package enhances this default by en-
                   abling scalable versions of the (Type 1) CM fonts. If
                   not already installed with your LATEX it can be found
                   at ../tex-archive/macros/latex/contrib/type1cm/ at the
                   Comprehensive TEX Archive Network (CTAN), see [4–6].


Equations

A useful package for subnumbering each line of an equation array can be found
at ../tex-archive/macros/latex/contrib/supported/subeqnarray/ at the Com-
prehensive TEX Archive Network (CTAN), see [4–6].
 subeqnarray.sty defines the subeqnarray and subeqnarray* environ-
                 ments, which behave like the equivalent eqnarray and
                 eqnarray* environments, except that the individual
                 lines are numbered as 1a, 1b, 1c, etc.


Footnotes

 footmisc.sty      used with style option [bottom] places all footnotes at
                   the bottom of the page


Figures

 graphicx.sty      tool for including graphics files (preferrably eps files)


References

 default           Reference lists are numbered with the references being
                   cited in the text by their reference number
 natbib.sty        sorts reference entries in the author–year system (among
                   other features). N.B. This style must be installed when
                   the class option natbib is used, see Sect. 2.2
 cite.sty          generates compressed, sorted lists of numerical citations:
                   e.g. [8,11–16]; preferred style for books published in a
                   print version only


Index

 makeidx.sty       provides and interprets the command \printindex
                   which “prints” the externally generated index file *.ind.
 multicol.sty      balances out multiple columns on the last page of your
                   subject index, glossary or the like


                                      6

    N.B. Use the MakeIndex program together with one of the Springer styles
     svind.ist          for English texts
     svindd.ist         for German texts
    to generate a subject index automatically in accordance with Springer layout
    requirements. For a detailed documentation of the program and its usage we
    refer you to [1].


    2.4     SVProc Commands and Environments in Text Mode

    Use the command

\title{}

    to typeset the (unnumbered) heading of your contribution. (There is no coun-
    terpart to generate a numbered heading).
    Use the command

\toctitle{}

    if you want to alter the line break of your heading for the table of content.
    Use the command

\titlerunning{}

    if you need to abbreviate your heading to fit into the running head.
    Use the command

\author{}

    for your name(s). If there is more than one author, the names should be sepa-
    rated by \and.
    The author names will appear beneath the contribution’s title.
    Use the command

\tocauthor{}

    to change manually the list of authors to appear in the table of contents.
    Use the command

\authorrunning{}

    if there are more than two authors; abbreviate the list of authors to the main
    author’s name and add “et al.” for the running head.
    Use the command


                                            7

\institute[haffiliation details separated by commasi\emailhemail addressi]

    when the authors’ names and affiliations shall appear at the bottom of the
    contribution’s first page.
    Please list multiple authors and/or affiliations by using the command \and, cf.
    the example below:
    \institute{Princeton University, Princeton NJ 08544, USA,
    \email{I.Ekeland@princeton.edu},
    WWW home page: http://users/~iekeland/web/welcome.html
    \and
    Universit\’{e} de Paris-Sud,
    Laboratoire d’Analyse Num\’{e}rique, B\^{a}timent 425,
    F-91405 Orsay Cedex, France}
    Use the command

\maketitle

    to compile the header of your contribution.
    Use the command

\keywords{hkeyword listi}

    within and as last element of the abstract environment to specify your keywords.


    2.5      SVProc Commands in Math Mode

    Use the new or enhanced symbol commands provided by the SVProc document
    class:
 \D       upright d for differential d
 \I       upright i for imaginary unit
 \E       upright e for exponential function
 \tens    depicts tensors as sans serif upright
 \vec     depicts vectors as boldface characters instead of the arrow accent

    N.B. By default the SVProc document class depicts Greek letters as italics
    because they are mostly used to symbolize variables. However, when used as
    operators, abbreviations, physical units, etc. they should be set upright.
    All upright upper-case Greek letters have been defined in the SVProc document
    class and are taken from the TEX alphabet.
    Use the command prefix

\var...

    with the upper-case name of the Greek letter to set it upright, e.g. \varDelta.


                                              8

       Many upright lower-case Greek letters have been defined in the SVProc doc-
       ument class and are taken from the PostScript Symbol font.
       Use the command prefix

\u...

       with the lower-case name of the Greek letter to set it upright, e.g. \umu.
       If you need to define further commands use the syntax below as an example:

\newcommand{\ualpha}{\allmodesymb{\greeksym}{a}}



       2.6    SVProc Theorem-Like Environments

       For individual text structures such as theorems, definitions, and examples, the
       SVProc document class provides a number of pre-defined environments which
       conform with the specific Springer layout requirements.
       Use the environment command
\begin{hname of environmenti}[hoptional material i]
htext for that environmenti
\end{hname of environmenti}

       for the newly defined environments.
       Unnumbered environments will be produced by
       claim and proof.
       Numbered environments will be produced by
       case, conjecture, corollary, definition, example, exercise, lemma, note,
       problem, property, proposition, question, remark, solution, and theorem.
       The optional argument [hoptional material i] lets you specify additional text
       which will follow the environment caption and counter.
       Use the new symbol command

\qed

       to produce an empty square at the end of your proof.
       Furthermore the functions of the standard \newtheorem command have been
       enhanced to allow a more flexible font selection. All standard functions though
       remain intact (e.g. adding an optional argument specifying additional text after
       the environment counter).




                                              9

    Use the new Springer mechanism

\spdefaulttheorem{henv namei}{hcaptioni}{hcap fonti}{hbody fonti}

    to define an environment compliant with the selected class options (see Sect. 2.2)
    and designed as the predefined Springer theorem-like environments.
    The argument {henv namei} specifies the environment name; {hcaptioni} spec-
    ifies the environment’s heading; {hcap fonti} and {hbody fonti} specify the font
    shape of the caption and the text body.
    N.B. If you want to use optional arguments in your definition of a new theorem-
    like environment as done in the standard \newtheorem command, see below.
    Use the new Springer mechanism

\spnewtheorem{henv namei}[hnumbered likei]{hcaptioni}{hcap fonti}{hbody fonti}

    to define an environment that shares its counter with another predefined envi-
    ronment [hnumbered likei].
    The optional argument [hnumbered likei] specifies the environment with which
    to share the counter.
    N.B. If you select the class option “envcountsame” the only valid “numbered
    like” argument is [theorem].
    Use the newly defined Springer mechanism

\spnewtheorem{henv namei}{hcaptioni}[hhwithinii]{hcap fonti}{hbody fonti}

    to define an environment whose counter is prefixed by either the chapter or
    section number (use [chapter] or [section] for [hwithini]).
    Use the newly defined Springer mechanism

\spnewtheorem*{henv namei}{hcaptioni}{hcap fonti}{hbody fonti}

    to define an unnumbered environment such as the pre-defined unnumbered en-
    vironments claim and proof.
    Use the newly defined environment

\begin{theopargself}
...
\end{theopargself}

    as a wrapper to any theorem-like environment defined with the Springer mech-
    anism. It suppresses the brackets of the optional argument specifying additional
    text after the environment counter.




                                           10

References
[1] L. Lamport: LATEX: A Document Preparation System 2nd ed. (Addison-
    Wesley, Reading, Ma 1994)

[2] M. Goossens, F. Mittelbach, A. Samarin: The LATEX Companion (Addison-
    Wesley, Reading, Ma 1994)
[3] D. E. Knuth: The TEXbook (Addison-Wesley, Reading, Ma 1986) revised
    to cover TEX3 (1991)

[4] TEX Users Group (TUG), http://www.tug.org
[5] Deutschsprachige Anwendervereinigung TEX e.V. (DANTE), Heidelberg,
    Germany, http://www.dante.de
[6] UK TEX Users’ Group (UK-TuG), http://uk.tug.org




                                  11
<!-- end extract -->

</details>

<details><summary>splnproc2311.docm</summary>

<!-- extract splnproc2311.docm 1b7358d3f5f783e8fb2a0db194837ff637fda7aadeb7c27e953dac3df9725821 -->
Contribution Title
First Author1[0000-1111-2222-3333] and Second Author2[1111-2222-3333-4444]
1 Princeton University, Princeton NJ 08544, USA
2 Springer Heidelberg, Tiergartenstr. 17, 69121 Heidelberg, Germanylncs@springer.com
Abstract. The abstract should summarize the contents of the paper in short terms, i.e. 15–250 words.
Keywords: First Keyword, Second Keyword, Third Keyword.
First Section
A Subsection Sample
Please note that the first paragraph of a section or subsection is not indented. The first paragraphs that follows a table, figure, equation etc. does not have an indent, either.
Subsequent paragraphs, however, are indented.
Sample Heading (Third Level). Only two levels of headings should be numbered. Lower level headings remain unnumbered; they are formatted as run-in headings.
Sample Heading (Forth Level). The contribution should contain no more than four levels of headings. The following Table 1 gives a summary of all heading levels.
Table 1. Table captions should be placed above the tables.
Heading level
Example
Font size and style
Title (centered)
Lecture Notes
14 point, bold
1st-level heading
1 Introduction
12 point, bold
2nd-level heading
2.1 Printing Area
10 point, bold
3rd-level heading
Run-in Heading in Bold. Text follows
10 point, bold
4th-level heading
Lowest Level Heading. Text follows
10 point, italic
Displayed equations are centered and set on a separate line. 
x + y = z(1)
Please try to avoid rasterized images for line-art diagrams and schemas. Whenever possible, use vector graphics instead (see Fig. 1).

Fig. 1. A figure caption is always placed below the illustration. Short captions are centered, while long ones are justified. The macro button chooses the correct format automatically.
For citations of references, we prefer the use of square brackets and consecutive numbers. Citations using labels or the author/year convention are also acceptable. The following bibliography provides a sample reference list with entries for journal articles [1], an LNCS chapter [2], a book [3], proceedings without editors [4], as well as a URL [5].
Acknowledgments. A third level heading in 9-point font size at the end of the paper is used for general acknowledgments, for example: This study was funded by X (grant number Y).
Disclosure of Interests. It is now necessary to declare any competing interests or to specifically state that the authors have no competing interests. Please place the statement with a third level heading in 9-point font size beneath the (optional) acknowledgments, for example: The authors have no competing interests to declare that are relevant to the content of this article. Or: Author A has received research grants from Company W. Author B has received a speaker honorarium from Company X and owns stock in Company Y. Author C is a member of committee Z.
References
Author, F.: Article title. Journal 2(5), 99–110 (2016)
Author, F., Author, S.: Title of a proceedings paper. In: Editor, F., Editor, S. (eds.) CONFERENCE 2016, LNCS, vol. 9999, pp. 1–13. Springer, Heidelberg (2016)
Author, F., Author, S., Author, T.: Book title. 2nd edn. Publisher, Location (1999)
Author, F.: Contribution title. In: 9th International Proceedings on Proceedings, pp. 1–2. Publisher, Location (2010)
LNCS Homepage, http://www.springer.com/lncs, last accessed 2023/10/25



(Open Access Text)

Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting.
     Springer Nature will add OpenAccess standard text here during typesetting.Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting.
Springer Nature will add OpenAccess standard text here during typesetting.
<!-- end extract -->

</details>

<details><summary>splnproc2311_mac.docm</summary>

<!-- extract splnproc2311_mac.docm 5f65f0c2103805bf7344f6c92d8ba64b39de5c32e5b0f965702cd1146f87b2f8 -->
Contribution Title
First Author1[0000-1111-2222-3333] and Second Author2[1111-2222-3333-4444]
1 Princeton University, Princeton NJ 08544, USA
2 Springer Heidelberg, Tiergartenstr. 17, 69121 Heidelberg, Germanylncs@springer.com
Abstract. The abstract should summarize the contents of the paper in short terms, i.e. 15–250 words.
Keywords: First Keyword, Second Keyword, Third Keyword.
First Section
A Subsection Sample
Please note that the first paragraph of a section or subsection is not indented. The first paragraphs that follows a table, figure, equation etc. does not have an indent, either.
Subsequent paragraphs, however, are indented.
Sample Heading (Third Level). Only two levels of headings should be numbered. Lower level headings remain unnumbered; they are formatted as run-in headings.
Sample Heading (Forth Level). The contribution should contain no more than four levels of headings. The following Table 1 gives a summary of all heading levels.
Table 1. Table captions should be placed above the tables.
Heading level
Example
Font size and style
Title (centered)
Lecture Notes
14 point, bold
1st-level heading
1 Introduction
12 point, bold
2nd-level heading
2.1 Printing Area
10 point, bold
3rd-level heading
Run-in Heading in Bold. Text follows
10 point, bold
4th-level heading
Lowest Level Heading. Text follows
10 point, italic
Displayed equations are centered and set on a separate line. 
x + y = z(1)
Please try to avoid rasterized images for line-art diagrams and schemas. Whenever possible, use vector graphics instead (see Fig. 1).

Fig. 1. A figure caption is always placed below the illustration. Short captions are centered, while long ones are justified. The macro button chooses the correct format automatically.
For citations of references, we prefer the use of square brackets and consecutive numbers. Citations using labels or the author/year convention are also acceptable. The following bibliography provides a sample reference list with entries for journal articles [1], an LNCS chapter [2], a book [3], proceedings without editors [4], as well as a URL [5].
Acknowledgments. A third level heading in 9-point font size at the end of the paper is used for general acknowledgments, for example: This study was funded by X (grant number Y).
Disclosure of Interests. It is now necessary to declare any competing interests or to specifically state that the authors have no competing interests. Please place the statement with a third level heading in 9-point font size beneath the (optional) acknowledgments, for example: The authors have no competing interests to declare that are relevant to the content of this article. Or: Author A has received research grants from Company W. Author B has received a speaker honorarium from Company X and owns stock in Company Y. Author C is a member of committee Z.
References
Author, F.: Article title. Journal 2(5), 99–110 (2016)
Author, F., Author, S.: Title of a proceedings paper. In: Editor, F., Editor, S. (eds.) CONFERENCE 2016, LNCS, vol. 9999, pp. 1–13. Springer, Heidelberg (2016)
Author, F., Author, S., Author, T.: Book title. 2nd edn. Publisher, Location (1999)
Author, F.: Contribution title. In: 9th International Proceedings on Proceedings, pp. 1–2. Publisher, Location (2010)
LNCS Homepage, http://www.springer.com/lncs, last accessed 2023/10/25



(Open Access Text)

Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting.
     Springer Nature will add OpenAccess standard text here during typesetting.Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting. Springer Nature will add OpenAccess standard text here during typesetting.
Springer Nature will add OpenAccess standard text here during typesetting.
<!-- end extract -->

</details>

<details><summary>templates/figure.pdf</summary>

<!-- extract templates/figure.pdf 9eea72fe3d017f592a864356710f7b2f5e68b015b3fc6443a5e56ad6aa9c961b -->

<!-- end extract -->

</details>
