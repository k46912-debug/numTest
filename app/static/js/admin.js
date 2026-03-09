async function updateDashboard() {
    try {
        // 更新最新數值
        const latestRes = await fetch('/api/latest');
        const latest = await latestRes.json();
        
        const valueEl = document.getElementById('latestValue');
        const badgeEl = document.getElementById('statusBadge');
        const timeEl = document.getElementById('lastUpdated');

        if (latest) {
            valueEl.textContent = latest.value;
            badgeEl.textContent = latest.status === 'danger' ? '危險' : '正常';
            badgeEl.className = `badge ${latest.status}`;
            timeEl.textContent = new Date().toLocaleTimeString();
            
            // 如果最新一筆是危險，可以增加視覺提示或聲音（選配）
        }

        // 更新歷史列表
        const listRes = await fetch('/api/numbers');
        const history = await listRes.json();
        
        const tbody = document.getElementById('historyBody');
        tbody.innerHTML = '';
        
        history.forEach(item => {
            const tr = document.createElement('tr');
            if (item.status === 'danger') tr.className = 'row-danger';
            
            tr.innerHTML = `
                <td>${item.id}</td>
                <td>${item.value}</td>
                <td>${item.status === 'danger' ? '危險' : '正常'}</td>
                <td>${new Date(item.created_at).toLocaleString()}</td>
            `;
            tbody.appendChild(tr);
        });

    } catch (err) {
        console.error('輪詢失敗:', err);
    }
}

// 每 3 秒執行一次
setInterval(updateDashboard, 3000);

// 頁面載入後先執行一次
document.addEventListener('DOMContentLoaded', updateDashboard);
