# gui/pages/Dashboard/SideBar.js - Documentation

## File Metadata
- **Path**: `gui/pages/Dashboard/SideBar.js`
- **Type**: .js
- **Size**: 1,870 bytes
- **Lines**: 44
- **Words**: ~153
- **Last Modified**: See git history

---

## Original Source Code

```javascript
import React, {useState} from 'react';
import Image from 'next/image';
import styles from './Dashboard.module.css';
import {getUserClick, openNewTab} from "@/utils/utils";

export default function SideBar({onSelectEvent, env}) {
    const [sectionSelected, setSelection] = useState('');

    const sections = [
        { name: 'agents', icon: '/images/agents_light.svg' },
        { name: 'toolkits', icon: '/images/tools_light.svg' },
        { name: 'apm', icon: '/images/apm.svg' },
        { name: 'knowledge', icon: '/images/knowledge.svg' },
        { name: 'models', icon: '/images/models.svg'},
    ];

    const handleClick = (value) => {
        getUserClick(value + "SIDEBAR ICON", {})
        setSelection(value);
        onSelectEvent(value);
        if (value === 'apm') {
            openNewTab(-9, "APM", "APM", false);
        }
    };

    return (
        <div className="side_bar">
            <Image width={72} height={56} className="cursor_default mt_4 mb_4"
                   src={env === 'PROD' ? '/images/superagi_logo_beta.png' : '/images/superagi_logo.png'} alt="super-agi-logo"/>

            {sections.map((section) => (
                <div key={section.name} className="w_100 mb_5">
                    <div onClick={() => handleClick(sectionSelected !== section.name ? section.name : '')}
                         className={`${styles.section} ${sectionSelected === section.name ? styles.selected : ''}`}>
                        <div className={styles.button_icon}>
                            <Image width={17} height={17} src={section.icon} alt={`${section.name}-icon`}/>
                        </div>
                        {section.name === 'apm' ? <div>APM</div> : <div>{section.name.charAt(0).toUpperCase() + section.name.slice(1)}</div>}
                    </div>
                </div>
            ))}
        </div>
    );
}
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

**Generated**: 2025-11-19T02:09:31.008189Z
