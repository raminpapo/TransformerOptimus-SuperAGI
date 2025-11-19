# gui/pages/Content/Marketplace/MarketplacePublic.js - Documentation

## File Metadata
- **Path**: `gui/pages/Content/Marketplace/MarketplacePublic.js`
- **Type**: .js
- **Size**: 1,554 bytes
- **Lines**: 39
- **Words**: ~94
- **Last Modified**: See git history

---

## Original Source Code

```javascript
import React from 'react';
import Image from "next/image";
import styles from './Market.module.css';
import Market from './Market';

export default function MarketplacePublic({env}) {
  const handleSignupClick = () => {
    if (env === 'PROD') {
      const url = localStorage.getItem('marketplace_tab') === 'market_models' ? 'https://models.superagi.com/' : 'https://app.superagi.com/';
      window.open(url, '_self');
    } else {
      window.location.href = '/';
    }
  };

  return (
    <div style={{height: '100vh', width: '100%'}}>
      <div className={styles.marketplace_public_container}>
        <div className="superAgiLogo" style={{paddingLeft: '15px'}}><Image width={132} height={24}
                                                                           style={{cursor: 'pointer'}}
                                                                           onClick={handleSignupClick}
                                                                           src="/images/sign-in-logo.svg"
                                                                           alt="super-agi-logo"/>
          <div className={styles.vertical_line}/>
          <div className={styles.topbar_heading}>&nbsp;Marketplace</div>
        </div>
        <div className={styles.marketplace_public_button}>
          <button className="primary_button" onClick={handleSignupClick}>Sign Up/Sign In</button>
        </div>
      </div>
      <div className={styles.marketplace_public_content}>
        <Market env={env}/>
      </div>
    </div>
  );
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

**Generated**: 2025-11-19T02:09:31.103040Z
