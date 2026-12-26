import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 5 },
    { duration: '1m', target: 20 },
    { duration: '1m', target: 40 },
    { duration: '30s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<300'],
  },
};

const BASE_URL = __ENV.BASE_URL || 'http://172.31.50.9:8080';

export default function () {
  const payload = JSON.stringify({
    tenure_months: 5,
    monthly_charges: 89.9,
    contract: 'month-to-month',
    internet_service: 'fiber',
    support_calls: 3,
  });

  const params = {
    headers: { 'Content-Type': 'application/json', 'Host': 'churn.local' },
  };

  const response = http.post(`${BASE_URL}/predict`, payload, params);

  check(response, {
    'status is 200': (r) => r.status === 200,
  });

  sleep(1);
}
