# gui/pages/Content/Knowledge/AddKnowledge.js - Documentation

## File Metadata
- **Path**: `gui/pages/Content/Knowledge/AddKnowledge.js`
- **Type**: .js
- **Size**: 1,755 bytes
- **Lines**: 46
- **Words**: ~97
- **Last Modified**: See git history

---

## Original Source Code

```javascript
import React, {useState, useEffect} from 'react';
import KnowledgeForm from "@/pages/Content/Knowledge/KnowledgeForm";

export default function AddKnowledge({internalId, sendKnowledgeData}) {
  const [knowledgeName, setKnowledgeName] = useState('');
  const [knowledgeDescription, setKnowledgeDescription] = useState('');
  const [selectedIndex, setSelectedIndex] = useState(null);

  useEffect(() => {
    const knowledge_name = localStorage.getItem("knowledge_name_" + String(internalId))
    if (knowledge_name) {
      setKnowledgeName(knowledge_name);
    }

    const knowledge_description = localStorage.getItem("knowledge_description_" + String(internalId))
    if (knowledge_description) {
      setKnowledgeDescription(knowledge_description);
    }

    const knowledge_index = localStorage.getItem("knowledge_index_" + String(internalId))
    if (knowledge_index) {
      setSelectedIndex(JSON.parse(knowledge_index));
    }
  }, [internalId])

  return (<>
    <div className="row">
      <div className="col-3"></div>
      <div className="col-6 col-6-scrollable">
        <KnowledgeForm internalId={internalId}
                       knowledgeId={null}
                       knowledgeName={knowledgeName}
                       setKnowledgeName={setKnowledgeName}
                       knowledgeDescription={knowledgeDescription}
                       setKnowledgeDescription={setKnowledgeDescription}
                       selectedIndex={selectedIndex}
                       setSelectedIndex={setSelectedIndex}
                       isEditing={false}
                       setIsEditing={null}
                       sendKnowledgeData={sendKnowledgeData}
        />
      </div>
      <div className="col-3"></div>
    </div>
  </>)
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

**Generated**: 2025-11-19T02:09:31.018529Z
