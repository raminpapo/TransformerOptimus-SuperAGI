# gui/pages/Content/Models/Models.js - Documentation

## File Metadata
- **Path**: `gui/pages/Content/Models/Models.js`
- **Type**: .js
- **Size**: 1,821 bytes
- **Lines**: 37
- **Words**: ~124
- **Last Modified**: See git history

---

## Original Source Code

```javascript
import React from "react";
import 'react-toastify/dist/ReactToastify.css';
import {createInternalId, getUserClick} from "@/utils/utils";

export default function Models({sendModelData, models}){

    const handleModelSelect = (model) => {
        getUserClick('Existing Model Clicked', {})
        model.contentType = 'Model'
        sendModelData(model)
    }

    return(
        <div id="models">
            <div className="container">
                <p className="text_14 mt_8 mb_12 ml_8">Models</p>
                <div className="w_100 mb_10">
                    <button className="secondary_button w_100"
                            onClick={() => {sendModelData({id: -5, name: "new model", contentType: "Add_Model", internalId: createInternalId()}); getUserClick('Add Model Clicked',{})}}>
                        + Add Model
                    </button>
                </div>

                {models && models.length > 0 ? <div className="vertical_selection_scroll w_100">
                    {models.map((model, index) => (
                        <div key={index}>
                            <div className="sidebar_box flex_dir_col align_start w_100" onClick={() => handleModelSelect(model)}>
                                <div className="text_ellipsis"><span className="text_13 lh_18 color_white text_ellipsis">{model.name.split('/')[1] || model.name}</span></div>
                                <div className="text_12 color_gray mt_4">by {model.name.includes('/') ? model.name.split('/')[0] : model.model_provider} · {model.model_provider}</div>
                            </div>
                        </div>
                    ))}
                </div> : <div className="form_label mt_20 horizontal_container justify_center">No Models found</div>}
            </div>
        </div>
    )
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

**Generated**: 2025-11-19T02:09:31.122423Z
