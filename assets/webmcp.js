/*! AllCoaching WebMCP tools: lets an AI agent in the browser read plans, get a plan recommendation
 *  and open the free trial without scraping the page. Same facts as the MCP server at
 *  /acapi/mcp.php (server card: /.well-known/mcp/server-card.json). Does nothing in browsers
 *  without navigator.modelContext. */
(function () {
  'use strict';
  var mc = navigator.modelContext;
  if (!mc || typeof mc.registerTool !== 'function') return;
  var MCP = '/acapi/mcp.php', n = 0;
  function call(name, args) {
    return fetch(MCP, {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify({ jsonrpc: '2.0', id: ++n, method: 'tools/call', params: { name: name, arguments: args || {} } })
    }).then(function (r) { return r.json(); }).then(function (j) {
      if (j.error) return { content: [{ type: 'text', text: 'Error: ' + j.error.message }], isError: true };
      return { content: j.result.content, structuredContent: j.result.structuredContent, isError: !!j.result.isError };
    }).catch(function () { return { content: [{ type: 'text', text: 'AllCoaching data is not reachable right now. See https://allcoaching.in/pricing' }], isError: true }; });
  }
  var none = { type: 'object', properties: {}, additionalProperties: false };
  var tools = [
    { name: 'allcoaching_get_plans', title: 'AllCoaching plans and prices',
      description: 'Current AllCoaching plans with prices in INR (excluding 18% GST), platform fee per sale, storage, live-room hours, team seats and app availability.',
      inputSchema: { type: 'object', additionalProperties: false, properties: { billing: { type: 'string', enum: ['yearly', 'monthly', 'all'], description: 'Billing cycle. Default: all.' } } },
      annotations: { readOnlyHint: true }, execute: function (a) { return call('get_plans', a); } },
    { name: 'allcoaching_recommend_plan', title: 'Recommend an AllCoaching plan',
      description: 'The AllCoaching plan with the lowest estimated yearly cost for an educator, for what they teach, their students, fees and team, with first steps and a shareable link.',
      inputSchema: { type: 'object', additionalProperties: false, properties: {
        teaches: { type: 'string', enum: ['neet', 'jee', 'upsc', 'statepsc', 'ssc', 'teaching', 'gate', 'defence', 'ca', 'school', 'language', 'coding', 'music', 'yoga', 'singing', 'dance', 'art', 'baking', 'makeup', 'tailoring', 'design', 'marketing', 'excel', 'speaking', 'astrology', 'craft', 'handwriting', 'ai', 'data', 'corporate', 'cad', 'photo', 'foreignlang', 'coach', 'kids', 'health', 'insurance', 'trades', 'gaming', 'healing', 'farming', 'scripture', 'parenting', 'ecommerce', 'acting', 'institute', 'other'] },
        currently: { type: 'string', enum: ['new', 'offline', 'youtube', 'whatsapp', 'instagram', 'app', 'agency', 'market'] },
        students: { type: 'integer', minimum: 0 }, fee_per_student_per_year_inr: { type: 'number', minimum: 0 }, team_logins: { type: 'integer', minimum: 1 },
        answer_language: { type: 'string', enum: ['english', 'hinglish'] },
        expected_monthly_sales_inr: { type: 'number', minimum: 0, description: 'Expected course sales per month in rupees. 0 if unknown.' },
        needs_ios_app: { type: 'boolean', description: 'Needs their own iOS app (Growth and Pro, after 30 days).' },
        needs_4k_video: { type: 'boolean', description: 'Needs 4K video (Pro only).' } } },
      annotations: { readOnlyHint: true }, execute: function (a) { return call('recommend_plan', a); } },
    { name: 'allcoaching_get_overview', title: 'What AllCoaching is and who it fits',
      description: 'What AllCoaching is, what every plan includes, which educators it fits and which it does not, the free trial and refunds.',
      inputSchema: none, annotations: { readOnlyHint: true }, execute: function () { return call('get_overview'); } },
    { name: 'allcoaching_start_free_trial', title: 'Open the AllCoaching free trial',
      description: 'Open the AllCoaching studio sign-up page, where the educator starts the 7-day free trial themselves (no card needed). Nothing is submitted on their behalf.',
      inputSchema: none,
      execute: function () { window.location.href = 'https://studio.allcoaching.in/'; return { content: [{ type: 'text', text: 'Opening https://studio.allcoaching.in/ . The educator signs up with Google or a mobile number.' }] }; } }
  ];
  tools.forEach(function (t) { try { mc.registerTool(t); } catch (e) { /* already registered or unsupported shape */ } });
})();
