const express = require('express');
const app = express();
const PORT = process.env.PORT || ${{ values.port }};

app.use(express.json());

app.get('/', (req, res) => res.json({ service: '${{ values.serviceName }}', status: 'running', version: '1.0.0' }));
app.get('/health', (req, res) => res.json({ status: 'ok', timestamp: new Date().toISOString() }));

app.listen(PORT, () => console.log(`${{ values.serviceName }} running on port ${PORT}`));
