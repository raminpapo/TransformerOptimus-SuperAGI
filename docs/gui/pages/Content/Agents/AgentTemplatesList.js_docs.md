# gui/pages/Content/Agents/AgentTemplatesList.js - Documentation

## File Metadata
- **Path**: `gui/pages/Content/Agents/AgentTemplatesList.js`
- **Type**: .js
- **Size**: 6,202 bytes
- **Lines**: 126
- **Words**: ~368
- **Last Modified**: See git history

---

## Original Source Code

```javascript
import React, {useEffect, useState} from "react";
import Image from "next/image";
import styles from '../Marketplace/Market.module.css';
import {fetchAgentTemplateListLocal} from "@/pages/api/DashboardService";
import AgentCreate from "@/pages/Content/Agents/AgentCreate";
import {setLocalStorageValue, openNewTab, getUserClick} from "@/utils/utils";

export default function AgentTemplatesList({
                                             sendAgentData,
                                             knowledge,
                                             selectedProjectId,
                                             fetchAgents,
                                             toolkits,
                                             organisationId,
                                             internalId,
                                             sendKnowledgeData,
                                             env
                                           }) {
  const [agentTemplates, setAgentTemplates] = useState([])
  const [createAgentClicked, setCreateAgentClicked] = useState(false)
  const [sendTemplate, setSendTemplate] = useState(null)

  useEffect(() => {
    fetchAgentTemplateListLocal()
      .then((response) => {
        const data = response.data || [];
        setAgentTemplates(data);
      })
      .catch((error) => {
        console.error('Error fetching agent templates:', error);
      });
  }, [])

  useEffect(() => {
    if (internalId !== null) {
      const agent_create_click = localStorage.getItem("agent_create_click_" + String(internalId)) || 'false';
      if (agent_create_click) {
        setCreateAgentClicked(JSON.parse(agent_create_click));
      }
    }
  }, [internalId])

  function redirectToCreateAgent() {
    getUserClick('Agent Creating From Scratch', {})
    setLocalStorageValue("agent_create_click_" + String(internalId), true, setCreateAgentClicked);
  }

  function openMarketplace() {
    getUserClick('Going To Marketplace to see Agent Templates', {})
    openNewTab(-4, "Marketplace", "Marketplace", false);
    localStorage.setItem('marketplace_tab', 'market_agents');
  }

  function handleTemplateClick(item) {
    getUserClick('Agent Creating Using Template', {'Template Name': item.name})
    setSendTemplate(item);
    setLocalStorageValue("agent_create_click_" + String(internalId), true, setCreateAgentClicked);
  }

  return (
    <div>
      {!createAgentClicked ?
        <div>
          <div className='row' style={{marginTop: '10px'}}>
            <div className='col-12'>
                        <span className={styles.description_heading}
                              style={{
                                fontWeight: '400',
                                verticalAlign: 'text-top',
                                marginLeft: '10px',
                                fontSize: '16px'
                              }}>Choose a template</span>
              <button className="primary_button" onClick={redirectToCreateAgent}
                      style={{float: 'right', marginRight: '3px'}}>&nbsp;Build From Scratch
              </button>
            </div>
          </div>
          <div className={styles.rowContainer}
               style={{maxHeight: '78vh', overflowY: 'auto', marginTop: '10px', marginLeft: '3px'}}>
            {agentTemplates.length > 0 ? <div className="marketplaceGrid3">
              {agentTemplates.map((item) => (
                <div className="market_containers cursor_pointer" key={item.id} style={{cursor: 'pointer', height: '85px'}}
                     onClick={() => handleTemplateClick(item)}>
                  <div style={{display: 'inline', overflow: 'auto'}}>
                    <div>{item.name}</div>
                    <div className={styles.tool_description}>{item.description}</div>
                  </div>
                </div>
              ))}
              <div className="market_containers cursor_pointer" style={{cursor: 'pointer', height: '85px', background: '#413C4F'}}
                   onClick={openMarketplace}>
                <div style={{display: 'inline', overflow: 'auto'}}>
                  <div style={{display: 'flex', justifyContent: 'space-between', gap: '0.3vw'}}>
                    <div style={{order: '0'}}><Image style={{marginTop: '-3px'}} width={16} height={16}
                                                     src="/images/marketplace.svg"
                                                     alt="arrow-outward"/>&nbsp;&nbsp;Browse templates from marketplace
                    </div>
                    <div style={{order: '1'}}><Image style={{marginTop: '-3px'}} width={16} height={16}
                                                     src="/images/arrow_outward.svg" alt="arrow-outward"/></div>
                  </div>
                  <div className={styles.tool_description}>
                    SuperAGI marketplace offers a large selection of templates to choose from, so you are sure to find
                    one that is right for you!
                  </div>
                </div>
              </div>
            </div> : <div className={styles.empty_templates}>
              <div style={{textAlign: 'center'}}>
                <Image width={100} height={100} src="/images/marketplace_empty.svg" alt="empty-templates"/>
                <div style={{textAlign: 'center', color: 'white', marginTop: '15px', fontSize: '15px'}}>Browse templates
                  from marketplace
                </div>
                <div style={{marginTop: '15px', display: 'flex', justifyContent: 'center', alignItems: 'center'}}>
                  <button className="primary_button" onClick={openMarketplace}>Go to marketplace</button>
                </div>
              </div>
            </div>}
          </div>
        </div> : <AgentCreate sendKnowledgeData={sendKnowledgeData} knowledge={knowledge} internalId={internalId}
                              organisationId={organisationId} sendAgentData={sendAgentData}
                              selectedProjectId={selectedProjectId} fetchAgents={fetchAgents} toolkits={toolkits}
                              template={sendTemplate} env={env}/>}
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

**Generated**: 2025-11-19T02:09:31.086184Z
