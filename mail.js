/**
* RunScript: JavaScript runscript is used to run script.
* You should return message object
* The input arguments of the script is message. 
*/

var logger = JsLogger.serviceDebugLogger;

function hq_tool_debug_log(infoMessage) {
    var debugParam = new Message();
    debugParam.body = { "debug_info": String(infoMessage) };
    CloudServiceAccessor.process("app.service.Tools.tool_debug_assistant_create", debugParam);
}

var abia_email_to = ""
var adamawa_email_to = ""
var akwa_ibom_email_to = ""
var anambra_email_to = ""
var bauchi_email_to = ""
var bayelsa_email_to = ""
var benue_email_to = ""
var borno_email_to = ""
var cross_river = ""
var delta_email_to = ""
var ebonyi_email_to = ""
var edo_email_to = ""
var ekiti_email_to = ""
var enugu_email_to = ""
var gombe_email_to = ""
var imo_email_to = ""
var jigawa_email_to = ""
var kaduna_email_to = ""
var kano_email_to = ""
var katsina_email_to = ""
var kebbi_email_to = ""
var kogi_email_to = ""
var kwara_email_to = ""
var lagos_email_to = ""
var nasarawa_email_to = ""
var niger_email_to = ""
var ogun_email_to = ""
var ondo_email_to = ""
var osun_email_to = ""
var oyo_email_to = ""
var plateau_email_to = ""
var rivers_email_to = ""
var sokoto_email_to = ""
var taraba_email_to = ""
var yobe_email_to = ""
var zamfara_email_to = ""
var abuja_email_to = ""

var abia_copy_to = ""
var adamawa_copy_to = ""
var akwa_ibom_copy_to = ""
var anambra_copy_to = ""
var bauchi_copy_to = ""
var bayelsa_copy_to = ""
var benue_copy_to = ""
var borno_copy_to = ""
var cross_river_copy_to = ""
var delta_copy_to = ""
var ebonyi_copy_to = ""
var edo_copy_to = ""
var ekiti_copy_to = ""
var enugu_copy_to = ""
var gombe_copy_to = ""
var imo_copy_to = ""
var jigawa_copy_to = ""
var kaduna_copy_to = ""
var kano_copy_to = ""
var katsina_copy_to = ""
var kebbi_copy_to = ""
var kogi_copy_to = ""
var kwara_copy_to = ""
var lagos_copy_to = ""
var nasarawa_copy_to = ""
var niger_copy_to = ""
var ogun_copy_to = ""
var ondo_copy_to = ""
var osun_copy_to = ""
var oyo_copy_to = ""
var plateau_copy_to = ""
var rivers_copy_to = ""
var sokoto_copy_to = ""
var taraba_copy_to = ""
var yobe_copy_to = ""
var zamfara_copy_to = ""
var abuja_copy_to = ""

var ttinfo = message.body
// ===============david added
var adjusted = JavaScriptTimeUtil.plusHours(ttinfo.faultlastoccurtime, +1);
logger.error(" adjusted==== " + adjusted)
// ==============
var email = {}

abia_email_to = getEmails("abia_email_to")
adamawa_email_to = getEmails("adamawa_email_to")
akwa_ibom_email_to = getEmails("akwa_ibom_email_to")
anambra_email_to = getEmails("anambra_email_to")
bauchi_email_to = getEmails("bauchi_email_to")
bayelsa_email_to = getEmails("bayelsa_email_to")
benue_email_to = getEmails("benue_email_to")
borno_email_to = getEmails("borno_email_to")
cross_river_email_to = getEmails("cross_river_email_to")
delta_email_to = getEmails("delta_email_to")
ebonyi_email_to = getEmails("ebonyi_email_to")
edo_email_to = getEmails("edo_email_to")
ekiti_email_to = getEmails("ekiti_email_to")
enugu_email_to = getEmails("enugu_email_to")
gombe_email_to = getEmails("gombe_email_to")
imo_email_to = getEmails("imo_email_to")
jigawa_email_to = getEmails("jigawa_email_to")
kaduna_email_to = getEmails("kaduna_email_to")
kano_email_to = getEmails("kano_email_to")
katsina_email_to = getEmails("katsina_email_to")
kebbi_email_to = getEmails("kebbi_email_to")
kogi_email_to = getEmails("kogi_email_to")
kwara_email_to = getEmails("kwara_email_to")
lagos_email_to = getEmails("lagos_email_to")
nasarawa_email_to = getEmails("nasarawa_email_to")
niger_email_to = getEmails("niger_email_to")
ogun_email_to = getEmails("ogun_email_to")
ondo_email_to = getEmails("ondo_email_to")
osun_email_to = getEmails("osun_email_to")
oyo_email_to = getEmails("oyo_email_to")
plateau_email_to = getEmails("plateau_email_to")
rivers_email_to = getEmails("rivers_email_to")
sokoto_email_to = getEmails("sokoto_email_to")
taraba_email_to = getEmails("taraba_email_to")
yobe_email_to = getEmails("yobe_email_to")
zamfara_email_to = getEmails("zamfara_email_to")
abuja_email_to = getEmails("abuja_email_to")

abia_copy_to = getEmails("abia_copy_to")
adamawa_copy_to = getEmails("adamawa_copy_to")
akwa_ibom_copy_to = getEmails("akwa_ibom_copy_to")
anambra_copy_to = getEmails("anambra_copy_to")
bauchi_copy_to = getEmails("bauchi_copy_to")
bayelsa_copy_to = getEmails("bayelsa_copy_to")
benue_copy_to = getEmails("benue_copy_to")
borno_copy_to = getEmails("borno_copy_to")
cross_river_copy_to = getEmails("cross_river_copy_to")
delta_copy_to = getEmails("delta_copy_to")
ebonyi_copy_to = getEmails("ebonyi_copy_to")
edo_copy_to = getEmails("edo_copy_to")
ekiti_copy_to = getEmails("ekiti_copy_to")
enugu_copy_to = getEmails("enugu_copy_to")
gombe_copy_to = getEmails("gombe_copy_to")
imo_copy_to = getEmails("imo_copy_to")
jigawa_copy_to = getEmails("jigawa_copy_to")
kaduna_copy_to = getEmails("kaduna_copy_to")
kano_copy_to = getEmails("kano_copy_to")
katsina_copy_to = getEmails("katsina_copy_to")
kebbi_copy_to = getEmails("kebbi_copy_to")
kogi_copy_to = getEmails("kogi_copy_to")
kwara_copy_to = getEmails("kwara_copy_to")
lagos_copy_to = getEmails("lagos_copy_to")
nasarawa_copy_to = getEmails("nasarawa_copy_to")
niger_copy_to = getEmails("niger_copy_to")
ogun_copy_to = getEmails("ogun_copy_to")
ondo_copy_to = getEmails("ondo_copy_to")
osun_copy_to = getEmails("osun_copy_to")
oyo_copy_to = getEmails("oyo_copy_to")
plateau_copy_to = getEmails("plateau_copy_to")
rivers_copy_to = getEmails("rivers_copy_to")
sokoto_copy_to = getEmails("sokoto_copy_to")
taraba_copy_to = getEmails("taraba_copy_to")
yobe_copy_to = getEmails("yobe_copy_to")
zamfara_copy_to = getEmails("zamfara_copy_to")
abuja_copy_to = getEmails("abuja_copy_to")

var fInfo = fiberservice()
return main()

function main() {
    var email = new Message()
    email.body = {}
    email.body.title = setEmailTitle()
    email.body.content = getEmailContent()
    email.body.email_to = getEmailTo()
    email.body.email_cc = getCopyTo()
    email.body.data_type = "text/html;charset=utf-8";

    var response = new Message()
    response.body = { result: 'false' }
    try {
        // For Production
        var email_resp = CloudServiceAccessor.process("servicecreator.service.email.email_send_create", email)
        response.body.result = email_resp.body.result

        // For Testbed
        // var email_resp = CloudServiceAccessor.process("app.soap.SMS_Email.email_send_create",email)

        if (fiberservice().res) {
            // Send Fiber mail
            logger.error("fiberserviceDATA WAS TRUE ==== ")
            var fiberMailmes = new Message()
            fiberMailmes.body = {
                "cus_name": ttinfo.customer_name,
                "title": setEmailTitle(),
                "content": getEmailContent2(),
            }
            var fiberMailres = CloudServiceAccessor.process("servicecreator.service.enterpriseticket.send_fiber_mail", fiberMailmes)
            //  response.body.result = fiberMailres.body.result
        }
    }
    catch (e) { }
    return response
}

function getEmailContent() {
    return '<html xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word" xmlns:x="urn:schemas-microsoft-com:office:excel" xmlns:m="http://schemas.microsoft.com/office/2004/12/omml" xmlns="http://www.w3.org/TR/REC-html40"><head><meta http-equiv=Content-Type content="text/html; charset=iso-2022-jp"><meta name=Generator content="Microsoft Word 15 (filtered medium)"><style><!--' + '' + '--></style><!--[if gte mso 9]><xml><o:shapedefaults v:ext="edit" spidmax="1026" /></xml><![endif]--><!--[if gte mso 9]><xml><o:shapelayout v:ext="edit"><o:idmap v:ext="edit" data="1" /></o:shapelayout></xml><![endif]--></head>' +
        "<body lang=ZH-CN link='#0563C1' vlink='#954F72'><div class=WordSection1><p class=MsoNormal align=left style='text-align:left'><h1 lang=EN-US style='font-size:8.0pt;font-family:Tahoma,sans-serif;color:black;mso-fareast-language:ZH-CN;font-weight:700'>" +
        getSubject() + "</h1>" +
        "<table class=MsoNormalTable>" +
        "<thead style='background:#FFCB05;'>" +
        "<tr style='height:5.3pt'>" +

        "<th width=30% style='width:61.7pt;border:double windowtext 1.5pt;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;color:#00688F'>Customer Name<o:p></o:p></span></b></p>" +
        "</th>" +

        // Added by o00848998 @2023-11-03
        "<th width=30% style='width:61.7pt;border:double windowtext 1.5pt;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;color:#00688F'>Service Description<o:p></o:p></span></b></p>" +
        "</th>" +

        "<th width=20% style='border:double windowtext 1.5pt;border-left:none;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;color:#00688F'><o:p>Order ID</o:p></span></b></p>" +
        "</th>" +

        "<th width=20% style='border:double windowtext 1.5pt;border-left:none;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;color:#00688F'><o:p>Fault Occurrence Time</o:p></span></b></p>" +
        "</th>" +

        "</tr>" +
        "</thead>" +

        "<tbody>" +
        "<tr style='height:5.3pt'>" +

        "<td width=30% style='width:61.7pt;border:double windowtext 1.5pt;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;'>" + ttinfo.customer_name + "<o:p></o:p></span></b></p>" +
        "</td>" +

        // Added by o00848998 @2023-11-03
        "<td width=30% style='width:61.7pt;border:double windowtext 1.5pt;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;'>" + ttinfo.service_description + "<o:p></o:p></span></b></p>" +
        "</td>" +

        "<td width=20% style='border:double windowtext 1.5pt;border-left:none;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;'><o:p>" + ttinfo.orderid + "</o:p></span></b></p>" +
        "</td>" +

        "<td width=20% style='border:double windowtext 1.5pt;border-left:none;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;'><o:p>" + adjusted + "</o:p></span></b></p>" +
        "</td>" +

        "</tbody>" +
        "</table>" +
        getFooter() +
        "</div></body></html>"
}

function getEmailContent2() {
    return '<html xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word" xmlns:x="urn:schemas-microsoft-com:office:excel" xmlns:m="http://schemas.microsoft.com/office/2004/12/omml" xmlns="http://www.w3.org/TR/REC-html40"><head><meta http-equiv=Content-Type content="text/html; charset=iso-2022-jp"><meta name=Generator content="Microsoft Word 15 (filtered medium)"><style><!--' + '' + '--></style><!--[if gte mso 9]><xml><o:shapedefaults v:ext="edit" spidmax="1026" /></xml><![endif]--><!--[if gte mso 9]><xml><o:shapelayout v:ext="edit"><o:idmap v:ext="edit" data="1" /></o:shapelayout></xml><![endif]--></head>' +
        "<body lang=ZH-CN link='#0563C1' vlink='#954F72'><div class=WordSection1><p class=MsoNormal align=left style='text-align:left'><h1 lang=EN-US style='font-size:8.0pt;font-family:Tahoma,sans-serif;color:black;mso-fareast-language:ZH-CN;font-weight:700'>" +
        getSubject() + "</h1>" +
        "<table class=MsoNormalTable>" +
        "<thead style='background:#FFCB05;'>" +
        "<tr style='height:5.3pt'>" +

        "<th width=40% style='width:61.7pt;border:double windowtext 1.5pt;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;color:#00688F'>Customer Name<o:p></o:p></span></b></p>" +
        "</th>" +

        "<th width=50% style='width:61.7pt;border:double windowtext 1.5pt;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;color:#00688F'>Service Description<o:p></o:p></span></b></p>" +
        "</th>" +

        "<th width=30% style='border:double windowtext 1.5pt;border-left:none;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;color:#00688F'><o:p>Order ID</o:p></span></b></p>" +
        "</th>" +

        "<th width=25% style='border:double windowtext 1.5pt;border-left:none;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;color:#00688F'><o:p>Fault Occurrence Time</o:p></span></b></p>" +
        "</th>" +

        "<th width=25% style='border:double windowtext 1.5pt;border-left:none;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;color:#00688F'><o:p>3rd Party Fiber Segment</o:p></span></b></p>" +
        "</th>" +

        "</tr>" +
        "</thead>" +

        "<tbody>" +
        "<tr style='height:5.3pt'>" +
        "<td width=40% style='width:61.7pt;border:double windowtext 1.5pt;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;'>" + ttinfo.customer_name + "<o:p></o:p></span></b></p>" +
        "</td>" +

        "<tr style='height:5.3pt'>" +
        "<td width=50% style='width:61.7pt;border:double windowtext 1.5pt;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;'>" + ttinfo.service_description + "<o:p></o:p></span></b></p>" +
        "</td>" +

        "<td width=30% style='border:double windowtext 1.5pt;border-left:none;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;'><o:p>" + ttinfo.orderid + "</o:p></span></b></p>" +
        "</td>" +

        "<td width=25% style='border:double windowtext 1.5pt;border-left:none;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;'><o:p>" + adjusted + "</o:p></span></b></p>" +
        "</td>" +

        "<td width=25% style='border:double windowtext 1.5pt;border-left:none;padding:3.6pt 7.2pt 3.6pt 7.2pt;height:5.3pt'>" +
        "<p class=MsoNormal><b><span lang=EN-US style='font-size:12.0pt;'><o:p>" + fInfo.fiber3rd + "</o:p></span></b></p>" +
        "</td>" +
        "</tbody>" +

        "</table>" +
        getFooter() +
        "</div></body></html>"
}

function getEmails(email_type) {
    var request = new Message()
    request.body = { email_type: email_type }
    var response = CloudServiceAccessor.process("app.service.enterpriseticket.ett_email_recipient_get", request)
    return response.body.result.email_recipient
}

function getEmailTo() {
    if (ttinfo.state == "ABIA") return abia_email_to.split(",").join(";")
    else if (ttinfo.state == "ADAMAWA") return adamawa_email_to.split(",").join(";")
    else if (ttinfo.state == "AKWA IBOM") return akwa_ibom_email_to.split(",").join(";")
    else if (ttinfo.state == "ANAMBRA") return anambra_email_to.split(",").join(";")
    else if (ttinfo.state == "BAUCHI") return bauchi_email_to.split(",").join(";")
    else if (ttinfo.state == "BAYELSA") return bayelsa_email_to.split(",").join(";")
    else if (ttinfo.state == "BENUE") return benue_email_to.split(",").join(";")
    else if (ttinfo.state == "BORNO") return borno_email_to.split(",").join(";")
    else if (ttinfo.state == "CROSS RIVER") return cross_river_email_to.split(",").join(";")
    else if (ttinfo.state == "DELTA") return delta_email_to.split(",").join(";")
    else if (ttinfo.state == "EBONYI") return ebonyi_email_to.split(",").join(";")
    else if (ttinfo.state == "EDO") return edo_email_to.split(",").join(";")
    else if (ttinfo.state == "EKITI") return ekiti_email_to.split(",").join(";")
    else if (ttinfo.state == "ENUGU") return enugu_email_to.split(",").join(";")
    else if (ttinfo.state == "GOMBE") return gombe_email_to.split(",").join(";")
    else if (ttinfo.state == "IMO") return imo_email_to.split(",").join(";")
    else if (ttinfo.state == "JIGAWA") return jigawa_email_to.split(",").join(";")
    else if (ttinfo.state == "KADUNA") return kaduna_email_to.split(",").join(";")
    else if (ttinfo.state == "KANO") return kano_email_to.split(",").join(";")
    else if (ttinfo.state == "KATSINA") return katsina_email_to.split(",").join(";")
    else if (ttinfo.state == "KEBBI") return kebbi_email_to.split(",").join(";")
    else if (ttinfo.state == "KOGI") return kogi_email_to.split(",").join(";")
    else if (ttinfo.state == "KWARA") return kwara_email_to.split(",").join(";")
    else if (ttinfo.state == "LAGOS") return lagos_email_to.split(",").join(";")
    else if (ttinfo.state == "NASARAWA") return nasarawa_email_to.split(",").join(";")
    else if (ttinfo.state == "NIGER") return niger_email_to.split(",").join(";")
    else if (ttinfo.state == "OGUN") return ogun_email_to.split(",").join(";")
    else if (ttinfo.state == "ONDO") return ondo_email_to.split(",").join(";")
    else if (ttinfo.state == "OSUN") return osun_email_to.split(",").join(";")
    else if (ttinfo.state == "OYO") return oyo_email_to.split(",").join(";")
    else if (ttinfo.state == "PLATEAU") return plateau_email_to.split(",").join(";")
    else if (ttinfo.state == "RIVERS") return rivers_email_to.split(",").join(";")
    else if (ttinfo.state == "SOKOTO") return sokoto_email_to.split(",").join(";")
    else if (ttinfo.state == "TARABA") return taraba_email_to.split(",").join(";")
    else if (ttinfo.state == "YOBE") return yobe_email_to.split(",").join(";")
    else if (ttinfo.state == "ZAMFARA") return zamfara_email_to.split(",").join(";")
    else if (ttinfo.state == "FCT ABUJA") return abuja_email_to.split(",").join(";")
    else return " "
}

function getCopyTo() {
    if (ttinfo.state == "ABIA") return abia_copy_to.split(",").join(";")
    else if (ttinfo.state == "ADAMAWA") return adamawa_copy_to.split(",").join(";")
    else if (ttinfo.state == "AKWA IBOM") return akwa_ibom_copy_to.split(",").join(";")
    else if (ttinfo.state == "ANAMBRA") return anambra_copy_to.split(",").join(";")
    else if (ttinfo.state == "BAUCHI") return bauchi_copy_to.split(",").join(";")
    else if (ttinfo.state == "BAYELSA") return bayelsa_copy_to.split(",").join(";")
    else if (ttinfo.state == "BENUE") return benue_copy_to.split(",").join(";")
    else if (ttinfo.state == "BORNO") return borno_copy_to.split(",").join(";")
    else if (ttinfo.state == "CROSS RIVER") return cross_river_copy_to.split(",").join(";")
    else if (ttinfo.state == "DELTA") return delta_copy_to.split(",").join(";")
    else if (ttinfo.state == "EBONYI") return ebonyi_copy_to.split(",").join(";")
    else if (ttinfo.state == "EDO") return edo_copy_to.split(",").join(";")
    else if (ttinfo.state == "EKITI") return ekiti_copy_to.split(",").join(";")
    else if (ttinfo.state == "ENUGU") return enugu_copy_to.split(",").join(";")
    else if (ttinfo.state == "GOMBE") return gombe_copy_to.split(",").join(";")
    else if (ttinfo.state == "IMO") return imo_copy_to.split(",").join(";")
    else if (ttinfo.state == "JIGAWA") return jigawa_copy_to.split(",").join(";")
    else if (ttinfo.state == "KADUNA") return kaduna_copy_to.split(",").join(";")
    else if (ttinfo.state == "KANO") return kano_copy_to.split(",").join(";")
    else if (ttinfo.state == "KATSINA") return katsina_copy_to.split(",").join(";")
    else if (ttinfo.state == "KEBBI") return kebbi_copy_to.split(",").join(";")
    else if (ttinfo.state == "KOGI") return kogi_copy_to.split(",").join(";")
    else if (ttinfo.state == "KWARA") return kwara_copy_to.split(",").join(";")
    else if (ttinfo.state == "LAGOS") return lagos_copy_to.split(",").join(";")
    else if (ttinfo.state == "NASARAWA") return nasarawa_copy_to.split(",").join(";")
    else if (ttinfo.state == "NIGER") return niger_copy_to.split(",").join(";")
    else if (ttinfo.state == "OGUN") return ogun_copy_to.split(",").join(";")
    else if (ttinfo.state == "ONDO") return ondo_copy_to.split(",").join(";")
    else if (ttinfo.state == "OSUN") return osun_copy_to.split(",").join(";")
    else if (ttinfo.state == "OYO") return oyo_copy_to.split(",").join(";")
    else if (ttinfo.state == "PLATEAU") return plateau_copy_to.split(",").join(";")
    else if (ttinfo.state == "RIVERS") return rivers_copy_to.split(",").join(";")
    else if (ttinfo.state == "SOKOTO") return sokoto_copy_to.split(",").join(";")
    else if (ttinfo.state == "TARABA") return taraba_copy_to.split(",").join(";")
    else if (ttinfo.state == "YOBE") return yobe_copy_to.split(",").join(";")
    else if (ttinfo.state == "ZAMFARA") return zamfara_copy_to.split(",").join(";")
    else if (ttinfo.state == "FCT ABUJA") return abuja_copy_to.split(",").join(";")
    else return " "
}

function setEmailTitle() {
    if (ttinfo.originator.toLowerCase().indexOf('netboss') > -1) {
        return 'OWS-NETBOSS AUTOMATION - ' + ttinfo.customer_name + ' - ' + ttinfo.orderid;
    }
    else {
        return 'Manual Ticketing - ' + ttinfo.customer_name + ' - ' + ttinfo.orderid;
    }
}

function getSubject() {
    return '<p>Hello Team,</p><p>Kindly be informed that the above named customer’s service is DOWN</p><p>There is need to perform further troubleshooting, isolate cause of problem and resolve issue</p>'
}

function getFooter() {
    return '<p>Regards,</p><p>Enterprise NOC</p>'
}

function fiberservice() {
    var request = new Message()
    request.body = {
        // "customer_name": ttinfo.customer_name
         "customer_name": "CHEVRON LOS WARRI"
    };
    var response = CloudServiceAccessor.process("servicecreator.service.enterpriseticket.ett_customer_info_get", request)
    logger.error(" fiberservice==== " + JSON.stringify(response))
    logger.error(" fiberservice==== " +  response.body.result.email_fiber_vendor)
    if (response && response.body && response.body.result && response.body.result.email_fiber_vendor) {
        logger.error("WE GOT HERE =====>> FIBERSERVICE" )
        return {
            "res": true,
            "vend": response.body.result.email_fiber_vendor,
            "fiber3rd": response.body.result.third_party_fiber_segment
        }

    } else {
        return false
    }
}