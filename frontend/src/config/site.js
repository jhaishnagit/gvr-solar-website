export const labels={home:'Home',about:'About',services:'Services',products:'Products',projects:'Projects',gallery:'Gallery',videos:'Videos',news:'News',reviews:'Reviews',subsidy:'Subsidy',contact:'Contact'};
export const title=s=>s.replaceAll('_',' ').replaceAll('-',' ').replace(/^./,x=>x.toUpperCase());
export const enums={publish_status:['DRAFT','PUBLISHED','ARCHIVED'],review_status:['PENDING','APPROVED','REJECTED','HIDDEN'],project_status:['PLANNED','IN_PROGRESS','ON_HOLD','COMPLETED','CANCELLED'],enquiry_status:['NEW','CONTACTED','FOLLOW_UP','IN_PROGRESS','CONVERTED','COMPLETED','CANCELLED','CLOSED_LOST'],visibility:['PUBLIC','PRIVATE'],customer_status:['ACTIVE','INACTIVE'],address_type:['HOME','OFFICE','INSTALLATION','BILLING'],customer_type:['RESIDENTIAL','COMMERCIAL','INDUSTRIAL'],enquiry_type:['Residential Solar','Commercial Solar','Industrial Solar','Solar Products','Solar Subsidy','Other']};
export const bools=['is_active','is_primary','is_public','is_default'];
export const jsonFields=['features','specifications','setting_value'];
export const numeric=k=>k.endsWith('_id')||['rating','display_order','capacity_kw','capacity_value','panel_count','price','warranty_months'].includes(k);
export const solarSolutions=[['Residential solar','Rooftop solar for homes and everyday electricity needs.','⌂'],['Commercial solar','Solar solutions for offices, shops and commercial buildings.','▦'],['Industrial solar','Solar installations designed around industrial energy requirements.','⚡']];
export const solarClips=['/solar-field.mp4','/solar-rooftop.mp4','/solar-energy.mp4'];
