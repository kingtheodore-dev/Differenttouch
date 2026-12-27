export const Store={get(k,fallback){try{return JSON.parse(localStorage.getItem('alishaan:'+k))??fallback}catch{return fallback}},set(k,v){localStorage.setItem('alishaan:'+k,JSON.stringify(v))}};
