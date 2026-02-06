# 📡 API Documentation - InsightSphere AI

Complete guide for integrating social media APIs and using InsightSphere AI's features.

---

## Table of Contents
1. [Social Media API Integration](#social-media-api-integration)
2. [Claude AI Integration](#claude-ai-integration)
3. [Data Format Specifications](#data-format-specifications)
4. [API Response Examples](#api-response-examples)

---

## Social Media API Integration

### 1. Instagram Business API

#### Setup
1. Create Facebook App at [developers.facebook.com](https://developers.facebook.com)
2. Add Instagram Business Account
3. Get Access Token

#### Environment Variables
```bash
INSTAGRAM_API_TOKEN=your_instagram_token_here
```

#### Supported Metrics
- Reach
- Impressions
- Engagement Rate
- Profile Views
- Follower Count
- Media Type Performance

#### Example Data Structure
```json
{
  "data": [
    {
      "id": "123456789",
      "timestamp": "2024-02-01T10:30:00Z",
      "reach": 5000,
      "impressions": 7500,
      "engagement": 350,
      "media_type": "IMAGE",
      "likes": 300,
      "comments": 50
    }
  ]
}
```

---

### 2. LinkedIn Marketing API

#### Setup
1. Create LinkedIn App at [developer.linkedin.com](https://developer.linkedin.com)
2. Request API Access
3. Obtain OAuth Token

#### Environment Variables
```bash
LINKEDIN_API_TOKEN=your_linkedin_token_here
```

#### Supported Metrics
- Impressions
- Clicks
- Engagement Rate
- Follower Growth
- Post Reach
- Share Count

#### API Endpoints
```python
# Organization Posts
GET https://api.linkedin.com/v2/organizationalEntityShareStatistics

# Post Analytics
GET https://api.linkedin.com/v2/organizationPostStatistics
```

---

### 3. Twitter/X API v2

#### Setup
1. Apply for Developer Account at [developer.twitter.com](https://developer.twitter.com)
2. Create Project and App
3. Generate API Keys

#### Environment Variables
```bash
TWITTER_API_KEY=your_api_key
TWITTER_API_SECRET=your_api_secret
TWITTER_ACCESS_TOKEN=your_access_token
TWITTER_ACCESS_SECRET=your_access_secret
```

#### Supported Metrics
- Tweet Impressions
- Engagements
- Retweets
- Likes
- Replies
- Profile Visits

#### Rate Limits
- Tweet lookup: 300 requests/15 min
- User timeline: 1500 requests/15 min
- Search: 180 requests/15 min

---

### 4. Facebook Graph API

#### Setup
1. Create Facebook App
2. Add Facebook Login Product
3. Generate User or Page Access Token

#### Environment Variables
```bash
FACEBOOK_API_TOKEN=your_facebook_token
```

#### Supported Metrics
- Post Reach
- Impressions
- Engagement (reactions, comments, shares)
- Page Views
- Video Views

#### API Example
```python
import requests

url = f"https://graph.facebook.com/v18.0/{page_id}/insights"
params = {
    'access_token': token,
    'metric': 'page_impressions,page_engaged_users',
    'period': 'day'
}
response = requests.get(url, params=params)
```

---

## Claude AI Integration

### Setup

1. **Get API Key**
   - Sign up at [console.anthropic.com](https://console.anthropic.com)
   - Generate API key
   - Add to environment variables

2. **Configuration**
```bash
ANTHROPIC_API_KEY=sk-ant-api03-...
ENABLE_REAL_AI=true
```

### Features

#### 1. Natural Language Queries
```python
# User asks: "What's my average reach?"
# AI responds with data-driven insights
```

#### 2. Predictive Analytics
```python
# User asks: "Predict my growth for next month"
# AI analyzes trends and forecasts
```

#### 3. Platform Comparison
```python
# User asks: "Compare Instagram vs LinkedIn"
# AI provides detailed comparison
```

### Usage in Code

```python
from core.ai_logic import SpaceAI

ai = SpaceAI()

# Get response
response = ai.chat_response("What's my best platform?", df)
print(response)

# Get insights
insights = ai.analyze(df)
for insight in insights:
    print(insight)
```

### API Limits
- Model: Claude Sonnet 4
- Max tokens per request: 200
- Rate limit: Varies by plan
- Cost: ~$3 per 1M tokens (input)

---

## Data Format Specifications

### CSV Upload Format

#### Required Columns (will be auto-mapped)
```csv
Date,Reach,Engagement,Platform,Type
2024-01-01,5000,3.5,Instagram,Photo
2024-01-02,6200,4.2,LinkedIn,Article
```

#### Column Name Mapping

| Standard Name | Accepted Variations |
|--------------|---------------------|
| **Date** | date, timestamp, created_date, post_date, published_date |
| **Reach** | reach, views, impressions, total_reach, audience_reached |
| **Engagement** | engagement, engagement_rate, likes, interactions, reactions |
| **Platform** | platform, source, network, sector, channel, social_network |
| **Type** | post_type, media_type, content_format, content_type |

#### Optional Columns
- `Comments`: Number of comments
- `Shares`: Number of shares/retweets
- `Clicks`: Click-through count
- `Video_Views`: For video content
- `Saves`: Number of saves/bookmarks

### Data Validation Rules

1. **Date Format**
   - ISO 8601: `2024-01-01` or `2024-01-01T10:30:00Z`
   - US Format: `01/01/2024`
   - European: `01.01.2024`

2. **Numeric Fields**
   - Reach: Integer >= 0
   - Engagement: Float (percentage or count)
   - Automatically converts engagement counts to percentages if >100

3. **Platform Names**
   - Case-insensitive
   - Auto-trimmed
   - Standardized (e.g., "instagram" → "Instagram")

4. **File Size Limits**
   - Max upload: 200 MB
   - Recommended: < 50 MB for best performance
   - Large files will be sampled

---

## API Response Examples

### 1. Data Processing Response

```python
{
  "status": "success",
  "data": {
    "rows_processed": 1000,
    "date_range": {
      "start": "2024-01-01",
      "end": "2024-02-01"
    },
    "platforms": ["Instagram", "LinkedIn", "Twitter"],
    "total_reach": 500000,
    "avg_engagement": 3.5
  }
}
```

### 2. AI Analysis Response

```python
{
  "insights": [
    "🚀 DOMINANT SECTOR: Instagram leading with 4.2% engagement",
    "📈 ML PROJECTION: +15.3% growth predicted for next cycle",
    "📡 PEAK SIGNAL: 8,500 units detected on 2024-01-15"
  ],
  "recommendations": [
    "Deploy 60% resources to Instagram for maximum ROI",
    "Leverage weekend posting for 30% engagement boost"
  ]
}
```

### 3. Forecast Data Response

```python
{
  "forecast": {
    "dates": ["2024-02-01", "2024-02-02", ...],
    "predicted_reach": [5200, 5350, 5500, ...],
    "confidence_interval": {
      "lower": [4800, 4950, ...],
      "upper": [5600, 5750, ...]
    },
    "growth_rate": "+12.5%"
  }
}
```

---

## Error Handling

### Common Error Codes

| Code | Description | Solution |
|------|-------------|----------|
| 401 | Invalid API key | Check environment variables |
| 429 | Rate limit exceeded | Implement retry with backoff |
| 500 | Server error | Check API status page |
| 400 | Invalid data format | Validate CSV structure |

### Error Response Format

```json
{
  "error": {
    "code": "INVALID_DATA",
    "message": "Column 'Date' not found in uploaded file",
    "details": {
      "found_columns": ["timestamp", "reach", "engagement"],
      "expected_columns": ["Date", "Reach", "Engagement"]
    }
  }
}
```

---

## Rate Limiting

### Best Practices

1. **Implement Exponential Backoff**
```python
import time

def fetch_with_retry(url, max_retries=3):
    for i in range(max_retries):
        try:
            response = requests.get(url)
            if response.status_code == 429:
                time.sleep(2 ** i)  # 1s, 2s, 4s
                continue
            return response
        except Exception as e:
            if i == max_retries - 1:
                raise
    return None
```

2. **Cache Responses**
```python
@st.cache_data(ttl=600)  # Cache for 10 minutes
def fetch_api_data(platform):
    return api_handler.fetch_live_data(platform)
```

3. **Batch Requests**
```python
# Instead of 100 individual requests
# Make 1 request for 100 items
```

---

## Webhook Integration (Advanced)

### Setup Webhook Endpoint

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/webhook/instagram', methods=['POST'])
def instagram_webhook():
    data = request.json
    # Process real-time updates
    return {'status': 'received'}, 200
```

### Supported Webhooks
- Instagram: Real-time post updates
- Facebook: Page insights
- LinkedIn: Company updates
- Twitter: Account activity

---

## Security Best Practices

1. **Never Hardcode API Keys**
   ```python
   # ❌ Bad
   api_key = "sk-ant-api03-..."
   
   # ✅ Good
   api_key = os.getenv('ANTHROPIC_API_KEY')
   ```

2. **Use HTTPS**
   - All API calls must use HTTPS
   - Validate SSL certificates

3. **Rotate Keys Regularly**
   - Monthly key rotation recommended
   - Immediately rotate if compromised

4. **Implement Rate Limiting**
   - Prevent abuse
   - Protect against DDoS

---

## Testing APIs

### 1. Instagram Test
```bash
curl -X GET "https://graph.instagram.com/me/media" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### 2. Claude AI Test
```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-sonnet-4-20250514",
    "max_tokens": 100,
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

---

## Support

For API integration issues:
- Documentation: [docs.insightsphere-ai.com/api](https://docs.insightsphere-ai.com/api)
- Email: api-support@insightsphere-ai.com
- GitHub: [Open Issue](https://github.com/username/insightsphere-ai/issues)
