import pathlib,re,sys
root=pathlib.Path.cwd()
pw=(root/"signing/keystore-password.txt").read_text().strip()
alias,vc,vn=sys.argv[1],sys.argv[2],sys.argv[3]
gs=list(root.glob("android/app/build.gradle"))+list(root.glob("app/build.gradle"))
g=gs[0]; s=g.read_text()
s=re.sub(r"versionCode\s+\d+","versionCode "+vc,s)
s=re.sub(r"versionName\s+\"[^\"]*\"","versionName \""+vn+"\"",s)
s=re.sub(r"(compileSdk|targetSdk)(Version)?\s+\d+",r"\1\2 35",s)
rel="../../signing/release.jks" if "android" in str(g) else "../signing/release.jks"
sign="signingConfigs { release { enableV1Signing true; enableV2Signing true; enableV3Signing true; storeFile file(\""+rel+"\"); storePassword \""+pw+"\"; keyAlias \""+alias+"\"; keyPassword \""+pw+"\" } }"
if "signingConfigs" not in s: s=s.replace("buildTypes {",sign+"\n    buildTypes {",1)
s=re.sub(r"(buildTypes\s*\{\s*release\s*\{)",r"\1\n            signingConfig signingConfigs.release",s,count=1)
g.write_text(s)
for v in root.glob("android/variables.gradle"):
    t=v.read_text(); t=re.sub(r"(compileSdkVersion|targetSdkVersion)\s*=\s*\d+",r"\1 = 35",t); v.write_text(t)
ms=list(root.glob("android/app/src/main/java/**/MainActivity.java"))+list(root.glob("app/src/main/java/**/MainActivity.java"))
m=ms[0]; j=m.read_text()
if "showExitDialog" not in j:
    ex=(root/"tools/exit.java.txt").read_text()
    if "getBridge" not in j: ex=ex.replace("(getBridge() != null) ? getBridge().getWebView() : null","webView")
    j=j.rstrip(); assert j.endswith("}"); j=j[:j.rfind("}")]+ex+"}\n"
    reg="        if (getBridge() != null && getBridge().getWebView() != null) getBridge().getWebView().addJavascriptInterface(new ExitBridge(), \"AndroidExit\");\n"
    if "getBridge" in j:
        j=re.sub(r"(registerPlugin\([^;]*;\n)",r"\1"+reg,j,count=1)
    else:
        j=re.sub(r"@Override\s+public void onBackPressed\(\) \{.*?\n    \}\n","",j,flags=re.S)
        j=re.sub(r"(webView\.loadUrl\([^;]*;\n)",r"\1        webView.addJavascriptInterface(new ExitBridge(), \"AndroidExit\");\n",j,count=1)
    m.write_text(j)
print("prepared",g,m,vc,vn)
