export const customerExplore = [
  ['services', 'Services'], ['products', 'Products'],
  ['completed-projects', 'Completed Projects'], ['photos', 'Photos & Images'],
  ['videos', 'Videos'], ['news', 'News & Updates'],
  ['subsidy', 'Subsidy Information'], ['contact', 'Contact & Get a Quote']
];
export const exploreResources = Object.fromEntries(customerExplore.map(([key]) => [key, ({'completed-projects':'projects',photos:'gallery'})[key] || key]));
