export function safeError(message){return Object.assign(new Error(message),{byodSafe:true});}
