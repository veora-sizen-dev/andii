import copy, hashlib, json, shutil, subprocess, tempfile, unittest, zipfile
from pathlib import Path
from scripts.hybrid_mobile.independent_verifier import verify

ROOT=Path(__file__).parents[2]
class IndependentVerifierTests(unittest.TestCase):
    def setUp(self):
        self.base=Path(tempfile.mkdtemp(prefix="independent-verifier-"))
        (self.base/"components").mkdir()
        (self.base/"components/a.txt").write_text("alpha\n")
        (self.base/"components/b.txt").write_text("beta\n")
        self.artifact=self.base/"app.aab"
        with zipfile.ZipFile(self.artifact,"w") as z:
            z.write(self.base/"components/a.txt","components/a.txt"); z.write(self.base/"components/b.txt","components/b.txt")
        comps=[]
        for n in ["components/a.txt","components/b.txt"]:
            data=(self.base/n).read_bytes(); comps.append({"name":n,"verification_path":n,"hashes":[{"alg":"SHA-256","content":hashlib.sha256(data).hexdigest()}]})
        self.sbom=self.base/"sbom.json"; self.sbom.write_text(json.dumps({"bomFormat":"CycloneDX","specVersion":"1.6","components":comps}))
        self.pub=self.base/"public.pem"; priv=self.base/"private.pem"; self.sig=self.base/"app.sig"
        if shutil.which("openssl") is None: self.skipTest("openssl unavailable")
        for cmd in [["openssl","genrsa","-out",str(priv),"2048"],["openssl","rsa","-in",str(priv),"-pubout","-out",str(self.pub)],["openssl","dgst","-sha256","-sign",str(priv),"-out",str(self.sig),str(self.artifact)]]:
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,0)
        self.bundle={"schema":"android-app-builder-independent-verification/1","records":[{"artifact_id":"android-release","artifact_path":"app.aab","artifact_sha256":hashlib.sha256(self.artifact.read_bytes()).hexdigest(),"sbom_path":"sbom.json","sbom_sha256":hashlib.sha256(self.sbom.read_bytes()).hexdigest(),"signature_path":"app.sig","signature_sha256":hashlib.sha256(self.sig.read_bytes()).hexdigest(),"public_key_path":"public.pem","components":comps}]}
    def tearDown(self): shutil.rmtree(self.base,ignore_errors=True)
    def test_real_bytes_and_signature_ready(self): self.assertEqual(verify(self.bundle,self.base)["decision"],"READY")
    def test_tampered_artifact_blocked(self): self.artifact.write_bytes(self.artifact.read_bytes()+b"tamper"); self.assertEqual(verify(self.bundle,self.base)["decision"],"BLOCKED")
    def test_tampered_component_blocked(self):
        b=copy.deepcopy(self.bundle); b["records"][0]["components"][0]["hashes"][0]["content"]="0"*64; self.assertEqual(verify(b,self.base)["decision"],"BLOCKED")
    def test_tampered_signature_blocked(self): self.sig.write_bytes(self.sig.read_bytes()+b"x"); self.assertEqual(verify(self.bundle,self.base)["decision"],"BLOCKED")
    def test_missing_file_blocked(self): self.pub.unlink(); self.assertEqual(verify(self.bundle,self.base)["decision"],"BLOCKED")

if __name__=="__main__": unittest.main()
