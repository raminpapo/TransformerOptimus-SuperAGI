# gui/pages/Content/APM/BarGraph.js - Documentation

## File Metadata
- **Path**: `gui/pages/Content/APM/BarGraph.js`
- **Type**: .js
- **Size**: 1,772 bytes
- **Lines**: 73
- **Words**: ~179
- **Last Modified**: See git history

---

## Original Source Code

```javascript
import React, {useEffect, useRef} from "react";
import * as echarts from 'echarts';

export const BarGraph = ({data, type, color}) => {
  const chartRef = useRef(null);
  const containerRef = useRef(null);

  useEffect(() => {
    const chartInstance = echarts.getInstanceByDom(chartRef.current);
    const chart = chartInstance ? chartInstance : echarts.init(chartRef.current);

    const option = {
      color: color,
      tooltip: {
        trigger: 'axis',
        axisPointer: {
          type: 'shadow'
        }
      },
      xAxis: {
        type: 'category',
        data: data.map(item => item.name),
        axisLabel: {
          interval: 0,
          rotate: 45,
          color: '#888'
        }
      },
      yAxis: {
        type: 'value',
        axisLabel: {
          formatter: function (value) {
            if (value >= 1000) {
              return `${value / 1000}k`;
            } else {
              return value;
            }
          }
        },
        splitLine: {
          lineStyle: {
            color: 'rgba(255, 255, 255, 0.08)'
          }
        }
      },
      series: [{
        data: data.map(item => type === 'tokens_per_call' ? (item.tokens_consumed / item.calls) : item[type]),
        type: 'bar'
      }],
      responsive: true
    };

    chart.setOption(option);

    const resizeObserver = new ResizeObserver(entries => {
      entries.forEach(entry => {
        chart.resize();
      });
    });

    resizeObserver.observe(containerRef.current);

    return () => resizeObserver.disconnect();
  }, [data, type]);

  return (
    <div ref={containerRef} style={{width: '100%', height: '100%'}}>
      <div ref={chartRef} style={{width: '100%', height: '100%'}}></div>
    </div>
  );
}

export default BarGraph;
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

**Generated**: 2025-11-19T02:09:31.027963Z
