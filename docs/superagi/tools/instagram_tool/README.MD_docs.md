# superagi/tools/instagram_tool/README.MD - Documentation

## File Metadata
- **Path**: `superagi/tools/instagram_tool/README.MD`
- **Type**: .md
- **Size**: 2,388 bytes
- **Lines**: 42
- **Words**: ~354
- **Last Modified**: See git history

---

## Original Source Code

```markdown
<p align=center>
<a href="https://superagi.co"><img src=https://superagi.co/wp-content/uploads/2023/05/SuperAGI_icon.png></a>
</p>

# SuperAGI Instagram Tool

The SuperAGI Instagram Tool works with the stable diffusion tool, generates an image & caption based on the goals defined by the user and posts it on their instagram business account.Currently will only work on the webapp

## ⚙️ Installation

### 🛠 **Setting Up of SuperAGI**
Set up the SuperAGI by following the instructions given (https://github.com/TransformerOptimus/SuperAGI/blob/main/README.MD)

If you've put the correct Google API key and Custom Search Engine ID, you'll be able to use the Google Search Tool as well.

### 🔧 **Instagram tool requirements**

Since the tool uses the official instagram graph API's to post media on user accounts, There are a few requirements:

You will need access to the following:

    1. An Instagram Business Account or Instagram Creator Account
    2. A Facebook Page connected to that account
    3. A Facebook Developer account that can perform Tasks on that Page
    4. A registered Facebook App with Basic settings configured

Once everything is set up, add the meta user access token (to be generated from facebook developer account), Facebook page ID (can be found on the facebook page connected to the instagram account under 'Page transparency' in 'About' section of the page ) and the stability API key to the correspponding toolkits.

Follow the steps given in the link to set up meta requirements: (https://developers.facebook.com/docs/instagram-api/getting-started)
Follow the link to generate stability API key: (https://dreamstudio.com/api/)

### 🔧 **Configuring in SuperAGI Dashboard:**

-You can add your meta user access token and facebook ID to the Instagram Toolkit Page and stability API key to the Image Generation Toolkit Page

## Running SuperAGI Instagram Tool

Once everything has been set up just run/schedule an agent with the goal explaining the media to be published and add instagram tool (which will automatically add stable diffusion tool)

## Warning

It is advised to run the instagram tool in restricted mode since it allows you to validate the photos generated. You can schedule agent runs (recurring runs are supported as well). Also, only one photo will be posted to your account in a run. To post multiple photos use recurring runs.
```

---

## High-Level Overview

This file is part of the SuperAGI repository infrastructure.
- **Purpose**: See content analysis below

---

## Detailed Walkthrough

---

## Usage Examples

See the source code above for usage details and configuration options.

---

## Performance & Security Notes

No specific security concerns identified in automated analysis.

---

## Related Files

No directly related files identified through import analysis.

---

## Tests & Verification

Testing guidelines depend on the file type and usage context.

---

## Additional Notes

This documentation was automatically generated. For the most up-to-date information, refer to the source code and git history.

**Generated**: 2025-11-19T02:09:30.131174Z
