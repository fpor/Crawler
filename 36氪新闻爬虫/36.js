const CryptoJS = require('crypto-js');
function GetContent(re) {
    var ne = CryptoJS.enc.Utf8.parse("efabccee-b754-4c");
    resp = CryptoJS.AES.decrypt(re, ne, {
        mode: CryptoJS.mode.ECB,
        padding: CryptoJS.pad.Pkcs7
    }).toString(CryptoJS.enc.Utf8).toString()
    return JSON.parse(resp)
}
