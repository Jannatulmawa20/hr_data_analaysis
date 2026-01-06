import csv
import io
import json

csv_data = """Metric,2024_SFCO,2024_SFF,2024_SFW,2024_SFJ,2025_SFCO,2025_SFF,2025_SFW,2025_SFJ
Average Total strength,155,2100,820,1150,161,2194,802,1535
Average working days (New joiners included),275,265,265,270,265,272,272,270
Attendance bonus:,0,8190025,2599750,6542875,0,945877.2727272727,280400,725902.2727272727
Average late days,58,21,27,28,45,18,25,30
Average late %,23,9,11,11,19,8,10,13
Average early out days,32,31,25,6,30,29,19,9
Average late % of staff,23,13,19,18,30,10,16,20
Average late % of worker,0,7,8,9,0,7,7.6,11
No of staff entitled for CL-SL,17,203,95,4,13,221,14,2
No of worker entitled for CL-SL,0,1186,386,1176,0,1250,525,1214
CL-SL payble amount staff,121355,679412,516106,27723,86030,3593085,101867,20307
CL-SL payble amount worker,0,5180147,2299576,6579726,0,9803928,3966849,9230939
CL-SL payable days staff,227,2169,1102,46,152,3433,169,33
CL-SL payable days worker,0,9340,5190,14273,0,1250,525,1214
No of staff entitled for EL,128,221,128,159,130,214,137,149
No of worker entitled for EL,0,1250,362,974,0,1480,449,1047
EL payble amount staff,3217568,3593085,2045244,2950754,3528197,3502743,2292264,2581821
EL payble amount worker,0,9803928,2621794,7537093,0,12824402,3943136,8752933
EL payable days staff,2038,3433,2104,2689,2115.4,3360.3,2219.68,2407
EL payable days worker,0,21389,5930,16277,0,26298,8402.96,17743
Average absenteeism rate,0.23,0.29,0.46,0.1705,0.6868545454545455,2.0665454545454547,2.1572727272727272,1.083709090909091
Average biological age of employees:,11,33,31,31,37.18181818181818,33.17363636363636,33.12818181818182,31.927272727272726
Average length of service of employees:,7.56,4.17,3.7,2.83,8.129090909090909,4.380909090909092,3.8900000000000006,3.222727272727272
Breakfast allowance:,3850,0,0,2280,1180,5890,6518,2683
Dinner allowance and Night allowance,208790,428160,0,858044,24804.545454545456,33285.90909090909,17174.136363636364,53440.545454545456
External cleaning service amount,0,8555955,2999185,4345169,0,6003298,2648287,2719014
External security service amount,1509346,3529109,0,2712330,10,18,0,12.363636363636363
Employee (Female):,12,1347,178,860,7.090909090909091,1340.5454545454545,159.1818181818182,868.4545454545455
Employee (Male):,146,860,600,675,158,914.8181818181819,658.0909090909091,678.6363636363636
Employee (service length 5 years or above):,14,753,244,386,85.9090909090909,671.2727272727273,241,414.54545454545456
Employee (service length below 5 years):,14,1455,538,1145,71.18181818181819,1563.5454545454545,576.3636363636364,1129.3636363636363
Employee (staff):,,,,,161,338,194,210
Employee (worker):,,,,,0,1930,625,1340
Employee retention number,,,,,2.6363636363636362,65.36363636363636,17.636363636363637,48.63636363636363
Employee retention rate,,,,,90.9090909090909,95.06181818181818,94.83636363636364,96.80363636363636
Employee turnover number/Outgoing people,,,,,2.6363636363636362,59.90909090909091,15.363636363636363,46.63636363636363
Employee turnover rate,0.035800000000000005,5.5964,2.8592,0.3569,1.6827272727272726,2.6854545454545455,1.869090909090909,3.1345454545454547
Employee turnover rate: maternity ,0,22,9,6,0,0.629090909090909,0.09090909090909091,0.18181818181818182
Festival bonus,4550695,31584247,16721978,22962764,498272.7272727273,3259679.909090909,1241021.7272727273,2335593.727272727
Gross salary & other charges (External Cleaning service):,0,8656996,2589583,4345169,0,545754.3636363636,240753.36363636365,247183.0909090909
Gross salary & other charges (External Security service):,1509346,3529109,0,2712330,1509346,3483034,0,2667509
Gross salary average/per employee:,36690.4566025641,17591.8275,19500.880833333333,19549.540833333333,47684.65972072773,17799.18181818182,38297.36363636364,19258.119545454545
Salary increment amount of staff,,612109,414055,381184,0,620600,512435,383440
Salary increment amount of worker,0,1281857,385066,953189,0,1668555,5103386,1145256
Gross salary of incoming employees:,107450,1897322,799121,1681422,107136.36363636363,1257747.5454545454,352952.45454545453,866906.8181818182
Gross salary of outgoing employees:,,,,,101886.36363636363,1061706.3636363635,246984.72727272726,809848.2727272727
Gross salary total of whole workforce of the company:,68127927,492358076,206664200,352707831,7857893.909090909,43715314.09090909,17445175,30381663.272727273
Holiday allowance,396160,65400,246490,319426,78045.45454545454,19166.181818181816,114603.27272727272,36730.63636363636
Humanitarian grant (internal fund):,,,,,,,,
Job advertisement: Bdjobs,13170,0,0,0,0,0,0,0
Lunch allowance:,,,,,24168.363636363636,4221.363636363636,19722.727272727272,1062.7272727272727
Lunch subsidy,,,,,34598.5,4122.5,19747.85714285714,5000
Maternity benefit:,0,2491807,390698,2129804,0,371981.8181818182,18103.454545454544,219897.9090909091
Maternity petitions:,,,,,0,5.7272727272727275,0.18181818181818182,5.545454545454546
Mobile allowance:,406450,87750,108137,101200,42872.72727272727,7690.909090909091,10363.636363636364,8100
New hires/Incoming/New recruited employees (total new entry in ERP):,21,817,328,538,,,,
Overtime expenses:,0,78782262,30195119,60720439,0,5751884.181818182,2712475,2416259.909090909
Overtime hours:,0,1092975,376233,828844,0,75240,37160.63636363636,37413.63636363636
Service benefit/gratuity,1873686,10419085,2412664,2030048,300933.9390909091,1025930.3636363636,261548.88,226871.72727272726
Tiffin/iftar allowance:,358625,5409934,3248749,3283715,49257.27272727273,548332.2727272727,498066.8181818182,248591.81818181818
Transportation,,,,,262750.9090909091,91280.18181818182,136176,64277.90909090909"""

# Parse CSV
reader = csv.reader(io.StringIO(csv_data))
rows = list(reader)
headers = rows[0]

units = ['SFCO', 'SFF', 'SFW', 'SFJ']
data_dict = {}
for row in rows[1:]:
    metric = row[0].strip()
    if not metric:
        continue
    data_dict[metric] = {}
    for i in range(1, len(headers)):
        col = headers[i]
        val = row[i].strip()
        data_dict[metric][col] = val if val else '0'

# FIXED: Safe escaping for single quotes in metric names
metric_list_items = []
for metric in data_dict:
    escaped_metric = metric.replace("'", "\\'")
    item = f'<li onclick="loadMetric(\'{escaped_metric}\')">{metric}</li>'
    metric_list_items.append(item)
metric_list_html = "".join(metric_list_items)

# Rest of the HTML (same beautiful version)
html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HR Vantage Dashboard</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.2/dist/chart.umd.min.js"></script>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        body {{
            margin: 0;
            font-family: 'Poppins', sans-serif;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            display: flex;
            min-height: 100vh;
        }}
        .sidebar {{
            background: linear-gradient(to bottom, #1e3a8a, #1e40af);
            color: white;
            width: 280px;
            height: 100vh;
            overflow-y: auto;
            transition: width 0.4s ease, padding 0.4s ease;
            padding: 30px 20px;
            box-shadow: 5px 0 15px rgba(0,0,0,0.1);
        }}
        .sidebar.hidden {{
            width: 0;
            padding: 0;
            overflow: hidden;
        }}
        .logo {{
            text-align: center;
            margin-bottom: 40px;
        }}
        .logo h2 {{
            font-weight: 700;
            letter-spacing: 1px;
        }}
        .sidebar ul {{
            list-style: none;
            padding: 0;
        }}
        .sidebar li {{
            padding: 12px 15px;
            cursor: pointer;
            border-radius: 10px;
            margin-bottom: 8px;
            transition: all 0.3s;
            font-size: 14px;
        }}
        .sidebar li:hover, .sidebar li.active {{
            background-color: rgba(255,255,255,0.2);
            transform: translateX(5px);
        }}
        .toggle-btn {{
            background: rgba(255,255,255,0.2);
            color: white;
            border: none;
            padding: 12px;
            cursor: pointer;
            margin-bottom: 30px;
            width: 100%;
            border-radius: 10px;
            font-weight: 600;
            transition: 0.3s;
        }}
        .toggle-btn:hover {{
            background: rgba(255,255,255,0.3);
        }}
        .main {{
            flex: 1;
            padding: 40px;
            overflow-y: auto;
        }}
        .header {{
            background: white;
            padding: 25px 30px;
            border-radius: 15px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.08);
            margin-bottom: 30px;
        }}
        .header h1 {{
            color: #1e3a8a;
            font-weight: 700;
            margin: 0;
        }}
        .header h2 {{
            color: #4b5563;
            font-weight: 500;
            margin: 10px 0 0;
        }}
        .card {{
            background: white;
            border-radius: 15px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.08);
            transition: transform 0.3s;
            height: 100%;
        }}
        .card:hover {{
            transform: translateY(-10px);
        }}
        .card-body {{
            padding: 30px;
            text-align: center;
        }}
        .card h5 {{
            color: #6b7280;
            font-weight: 500;
            margin-bottom: 15px;
        }}
        .card h4 {{
            font-size: 2rem;
            font-weight: 700;
            color: #1f2937;
        }}
        .variance-card h4 {{
            font-size: 1.8rem;
        }}
        .text-success {{ color: #10b981 !important; }}
        .text-danger {{ color: #ef4444 !important; }}
        .chart-container {{
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.08);
            margin: 40px 0;
        }}
        h4 {{
            color: #1e3a8a;
            font-weight: 600;
            margin-bottom: 20px;
        }}
        .table {{
            background: white;
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 8px 25px rgba(0,0,0,0.08);
        }}
        .table thead {{
            background: #1e3a8a;
            color: white;
        }}
        .table thead th {{
            font-weight: 600;
            padding: 15px;
        }}
        .table tbody td {{
            padding: 15px;
        }}
    </style>
</head>
<body>
    <div id="sidebar" class="sidebar">
        <div class="logo">
            <h2>HR Vantage</h2>
            <p class="text-light opacity-75">Analytics Suite</p>
        </div>
        <button class="toggle-btn" onclick="toggleSidebar()">← Hide Menu</button>
        <ul id="metricList">
            {metric_list_html}
        </ul>
    </div>
    <div class="main">
        <div class="header">
            <h1>HR Vantage ANALYTICS SUITE</h1>
            <h2>Dashboards > Comparative Analysis (2024 vs 2025)</h2>
        </div>
        <div id="content" class="mt-4"></div>
        
        <h4>Trend Analysis</h4>
        <div class="chart-container">
            <canvas id="trendChart" height="100"></canvas>
        </div>
        
        <h4>Detailed Breakdown by Unit</h4>
        <div class="table-responsive">
            <table class="table table-hover">
                <thead>
                    <tr>
                        <th>UNIT</th>
                        <th>2024 VALUE</th>
                        <th>2025 VALUE</th>
                        <th>DIFFERENCE</th>
                        <th>% CHANGE</th>
                    </tr>
                </thead>
                <tbody id="tableBody"></tbody>
            </table>
        </div>
    </div>

    <script>
        var data = {json.dumps(data_dict)};
        var chart = null;

        function toggleSidebar() {{
            const sidebar = document.getElementById('sidebar');
            sidebar.classList.toggle('hidden');
            const btn = document.querySelector('.toggle-btn');
            btn.textContent = sidebar.classList.contains('hidden') ? '→ Show Menu' : '← Hide Menu';
        }}

        function setActive(li) {{
            document.querySelectorAll('#metricList li').forEach(el => el.classList.remove('active'));
            li.classList.add('active');
        }}

        function loadMetric(metric) {{
            const clickedLi = event ? event.target : document.querySelector('#metricList li');
            setActive(clickedLi);

            var d = data[metric];
            if (!d) return;

            var units = ['SFCO', 'SFF', 'SFW', 'SFJ'];
            var total2024 = 0;
            var total2025 = 0;
            var unitData2024 = [];
            var unitData2025 = [];
            var isNumeric = true;

            units.forEach(u => {{
                var v24 = parseFloat(d['2024_' + u].replace(/,/g, '')) || 0;
                var v25 = parseFloat(d['2025_' + u].replace(/,/g, '')) || 0;
                if (isNaN(v24) || isNaN(v25)) isNumeric = false;
                total2024 += v24;
                total2025 += v25;
                unitData2024.push(v24);
                unitData2025.push(v25);
            }});

            var yoy = total2024 !== 0 ? ((total2025 - total2024) / total2024 * 100).toFixed(1) : 0;
            var variance = yoy > 0 ? '↑ INCREASE' : (yoy < 0 ? '↓ DECREASE' : 'NO CHANGE');
            var varianceClass = yoy > 0 ? 'text-success' : (yoy < 0 ? 'text-danger' : 'text-muted');

            var content = `
                <h3 class="mb-3">${{metric}}</h3>
                <p class="text-muted mb-4">Comparative Analysis of ${{metric.toLowerCase()}} across units.</p>
                <div class="row g-4">
                    <div class="col-md-4">
                        <div class="card">
                            <div class="card-body">
                                <h5>TOTAL 2024</h5>
                                <h4 class="text-primary">${{total2024.toLocaleString()}}</h4>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-4">
                        <div class="card">
                            <div class="card-body">
                                <h5>TOTAL 2025</h5>
                                <h4 class="text-indigo">${{total2025.toLocaleString()}}</h4>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-4">
                        <div class="card">
                            <div class="card-body variance-card">
                                <h5>YOY VARIANCE</h5>
                                <h4 class="${{varianceClass}}">${{Math.abs(yoy)}}% ${{variance}}</h4>
                            </div>
                        </div>
                    </div>
                </div>
            `;
            document.getElementById('content').innerHTML = content;

            var tb = '';
            units.forEach(u => {{
                var raw24 = d['2024_' + u].replace(/,/g, '');
                var raw25 = d['2025_' + u].replace(/,/g, '');
                var v24 = parseFloat(raw24) || 0;
                var v25 = parseFloat(raw25) || 0;
                var diff = v25 - v24;
                var pct = v24 !== 0 ? (diff / v24 * 100).toFixed(1) : (v25 > 0 ? '∞' : '0');
                var diffSign = diff > 0 ? '+' : (diff === 0 ? '' : '');
                var pctSign = parseFloat(pct) > 0 ? '+' : (parseFloat(pct) === 0 ? '' : '');
                var diffClass = diff > 0 ? 'text-success' : (diff < 0 ? 'text-danger' : 'text-muted');
                var pctClass = parseFloat(pct) > 0 ? 'text-success' : (parseFloat(pct) < 0 ? 'text-danger' : 'text-muted');
                tb += `<tr>
                    <td><strong>${{u}}</strong></td>
                    <td>${{d['2024_' + u]}}</td>
                    <td>${{d['2025_' + u]}}</td>
                    <td class="${{diffClass}}">${{diffSign}}${{diff.toLocaleString()}}</td>
                    <td class="${{pctClass}}">${{pctSign}}${{pct}}%</td>
                </tr>`;
            }});
            document.getElementById('tableBody').innerHTML = tb;

            var ctx = document.getElementById('trendChart').getContext('2d');
            if (chart) chart.destroy();
            chart = new Chart(ctx, {{
                type: 'bar',
                data: {{
                    labels: units,
                    datasets: [{{
                        label: '2024',
                        data: unitData2024,
                        backgroundColor: '#3b82f6',
                        borderRadius: 8,
                    }}, {{
                        label: '2025',
                        data: unitData2025,
                        backgroundColor: '#8b5cf6',
                        borderRadius: 8,
                    }}]
                }},
                options: {{
                    responsive: true,
                    plugins: {{
                        legend: {{ position: 'top' }},
                    }},
                    scales: {{
                        y: {{ beginAtZero: true, grid: {{ color: 'rgba(0,0,0,0.05)' }} }}
                    }}
                }}
            }});
        }}

        document.addEventListener('DOMContentLoaded', () => {{
            const firstLi = document.querySelector('#metricList li');
            if (firstLi) {{
                const firstMetric = firstLi.textContent.trim();
                loadMetric(firstMetric);
                firstLi.classList.add('active');
            }}
        }});
    </script>
</body>
</html>'''

# Save to file
with open('hr_dashboard_beautiful.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Dashboard successfully generated!")
print("Open 'hr_dashboard_beautiful.html' in my browser to view the dashboard.")