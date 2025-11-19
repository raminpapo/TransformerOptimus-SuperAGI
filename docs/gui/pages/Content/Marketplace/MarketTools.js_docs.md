# gui/pages/Content/Marketplace/MarketTools.js - Documentation

## File Metadata
- **Path**: `gui/pages/Content/Marketplace/MarketTools.js`
- **Type**: .js
- **Size**: 3,171 bytes
- **Lines**: 73
- **Words**: ~225
- **Last Modified**: See git history

---

## Original Source Code

```javascript
import React, {useEffect, useState} from "react";
import Image from "next/image";
import {fetchToolTemplateList} from "@/pages/api/DashboardService";
import {EventBus} from "@/utils/eventBus";
import {loadingTextEffect, excludedToolkits, returnToolkitIcon} from "@/utils/utils";
import axios from 'axios';

export default function MarketTools() {
  const [toolTemplates, setToolTemplates] = useState([])
  const [showMarketplace, setShowMarketplace] = useState(false);
  const [isLoading, setIsLoading] = useState(true)
  const [loadingText, setLoadingText] = useState("Loading Toolkits");

  useEffect(() => {
    loadingTextEffect('Loading Toolkits', setLoadingText, 500);

    if (window.location.href.toLowerCase().includes('marketplace')) {
      setShowMarketplace(true);
      axios.get('https://app.superagi.com/api/toolkits/marketplace/list/0')
        .then((response) => {
          const data = response.data || [];
          const filteredData = data?.filter((item) => !excludedToolkits().includes(item.name));
          setToolTemplates(filteredData);
          setIsLoading(false);
        })
        .catch((error) => {
          console.error('Error fetching tool templates:', error);
        });
    } else {
      fetchToolTemplateList()
        .then((response) => {
          const data = response.data || [];
          const filteredData = data?.filter((item) => !excludedToolkits().includes(item.name));
          setToolTemplates(filteredData);
          setIsLoading(false);
        })
        .catch((error) => {
          console.error('Error fetching tools:', error);
        });
    }
  }, []);

  function handleTemplateClick(item) {
    const contentType = 'tool_template';
    EventBus.emit('openTemplateDetails', {item, contentType});
  }

  return (
    <div className={showMarketplace ? 'ml_8' : 'ml_3'}>
      <div className="w_100 overflowY_auto mxh_78vh">
        {!isLoading ? <div>
          {toolTemplates.length > 0 ? <div className="marketplaceGrid3">{toolTemplates.map((item) => (
            <div className="market_containers cursor_pointer" key={item.id} onClick={() => handleTemplateClick(item)}>
              <div className="horizontal_container overflow_auto">
                <Image className="tool_icon" width={40} height={40} src={returnToolkitIcon(item.name)} alt="tool-icon"/>
                <div className="ml_12 mb_8">
                    <div>{item.name}</div>
                    <div className="color_gray lh_16">by SuperAgi&nbsp;<Image width={14} height={14} src="/images/is_verified.svg" alt="is_verified"/></div>
                </div>
              </div>
              <div className="text_ellipsis mt_6 color_gray">{item.description}</div>
            </div>
          ))}</div> : <div className="center_container mt_40">
            <Image width={150} height={60} src="/images/no_permissions.svg" alt="no-permissions"/>
            <span className="feed_title mt_8">No Tools found!</span>
          </div>}
        </div> : <div className="horizontal_container_center h_75vh">
          <div className="signInInfo text_16 ff_sourceCode">{loadingText}</div>
        </div>}
      </div>
    </div>
  )
};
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

**Generated**: 2025-11-19T02:09:31.106091Z
