import{_ as E}from"./DV1QwHFt.js";import{_ as D,l as F,j as $,m as j,g as k,w as C,s as G,k as O,z as S,o as r,a as t,b as c,d as m,c as i,p as A,q as L,v as Q,t as n,r as d,F as q,A as z,y as b}from"./3lh9o3Wf.js";import{m as U}from"./CfDHMump.js";import{w as V}from"./CbLPse67.js";const J={class:"container-fluid text-dark mb-3"},W={class:"d-flex justify-content-start bd-highlight mb-3 breadcrumb-custom"},H={class:"p-2"},Y={class:"p-2"},K={class:"nav-link"},X={key:0},Z={class:"card"},ee={class:"card-body"},te={class:"mb-3"},se={key:0,class:"text-danger"},ae=["disabled"],oe={key:0,class:"spinner-border spinner-border-sm me-2"},re={key:1},ie={class:"card mb-4"},le={class:"card-body"},ne={class:"row"},de={class:"col-md-6 mb-2"},ue={class:"col-md-6 mb-2"},ce={class:"col-md-6 mb-2"},me={class:"card mb-4"},be={class:"card-body"},pe={class:"text-center"},ve={key:0,class:"qr-wrapper"},fe=["src"],ge={key:1,class:"qr-number"},_e={key:2,class:"alert alert-warning mt-3"},he={class:"card mb-4"},ye={class:"card-body"},ke={class:"mb-3"},we={key:0,class:"text-danger"},xe={key:0,class:"mb-4"},Ce={class:"d-flex flex-wrap gap-3"},Ue=["src"],Re=["onClick"],Ne={class:"d-flex gap-2"},Te=["disabled"],Be={key:0,class:"spinner-border spinner-border-sm me-2"},Pe={__name:"upload_unit",setup(Ie){const R=V();F().getUserData(),$();const g=G().public.backendURL,p=b(!1),v=b(!1),_=b(!1),o=b({id:null,berat:"",barcode:"",barcode_image:""}),s=b({berat:"",fotos:[],errors:{berat:"",fotos:""}}),u=b([]);j(()=>{R.loading=!1});const w=a=>a?a.startsWith("http://")||a.startsWith("https://")?a:`${g}${a}`:"",N=async()=>{if(s.value.errors={berat:"",fotos:""},s.value.berat===""||s.value.berat===null){s.value.errors.berat="Berat wajib diisi.";return}p.value=!0;try{const a={berat:Number(s.value.berat)};console.log("Create unit:",a);const e=await $fetch(`${g}/api/units`,{method:"POST",body:a});console.log("Create unit response:",e),o.value={id:e.id,berat:e.berat??s.value.berat,barcode:e.barcode??"",barcode_image:e.barcode_image??e.barcodeImage??""},_.value=!0,U().status.success="Unit berhasil dibuat. QR Code berhasil dibuat.",document.documentElement.scrollTop=0,document.body.scrollTop=0}catch(a){console.error("Create unit error:",a),a?.data?s.value.errors={...s.value.errors,...a.data}:s.value.errors.berat="Gagal membuat unit."}finally{p.value=!1}},T=a=>{const e=a.target.files?.[0];if(!e)return;if(!["image/jpeg","image/jpg","image/png"].includes(e.type)){s.value.errors.fotos="File harus berupa JPG, JPEG, atau PNG.",a.target.value="";return}if(e.size>5*1024*1024){s.value.errors.fotos="Ukuran foto maksimal 5 MB.",a.target.value="";return}s.value.errors.fotos="",s.value.fotos.push(e);const f=new FileReader;f.onload=h=>{u.value.push(h.target.result)},f.readAsDataURL(e),a.target.value=""},B=a=>{u.value.splice(a,1),s.value.fotos.splice(a,1)},P=async()=>{if(!o.value.id){s.value.errors.fotos="ID unit tidak ditemukan.";return}if(s.value.fotos.length===0){s.value.errors.fotos="Silakan pilih foto terlebih dahulu.";return}v.value=!0,s.value.errors.fotos="";try{const a=new FormData;a.append("foto",s.value.fotos[0]),console.log("Upload photo unit:",o.value.id);const e=await $fetch(`${g}/api/units/${o.value.id}`,{method:"PUT",body:a});console.log("Upload photo response:",e),U().status.success="Foto unit berhasil disimpan!",s.value.fotos=[],u.value=[]}catch(a){console.error("Upload photo error:",a),a?.data?s.value.errors={...s.value.errors,...a.data}:s.value.errors.fotos="Gagal menyimpan foto."}finally{v.value=!1}},I=()=>{if(!o.value?.barcode_image)return;const a=w(o.value.barcode_image),e=globalThis.window.open("","_blank","width=400,height=600");e&&(e.document.write(`

    <!DOCTYPE html>

    <html>

    <head>

      <meta charset="UTF-8">

      <title>
        Print QR Code
      </title>


      <style>

        /* ======================================
           PAGE THERMAL 58MM
        ====================================== */

        @page {

          size: 58mm auto;

          margin: 0;

        }


        /* ======================================
           RESET
        ====================================== */

        * {

          box-sizing: border-box;

        }


        html,
        body {

          margin: 0;

          padding: 0;

          width: 58mm;

          background: #ffffff;

        }


        body {

          font-family: Arial, sans-serif;

          display: flex;

          justify-content: center;

        }


        /* ======================================
           LABEL
        ====================================== */

        .label {

          width: 58mm;

          padding-top: 1.5mm;

          padding-left: 2mm;

          padding-right: 2mm;

          padding-bottom: 3mm;

          display: flex;

          flex-direction: column;

          align-items: center;

          justify-content: flex-start;

          text-align: center;

        }


        /* ======================================
           QR CODE
        ====================================== */

        .qr {

          width: 52mm;

          height: 52mm;

          max-width: 100%;

          display: block;

          object-fit: contain;

          image-rendering: pixelated;

        }


        /* ======================================
           NOMOR BARCODE
        ====================================== */

        .number {

          margin-top: 1.5mm;

          font-size: 10pt;

          font-weight: bold;

          line-height: 1.2;

          letter-spacing: 0.5px;

          word-break: break-all;

        }


        /* ======================================
           INFORMASI
        ====================================== */

        .info {

          margin-top: 0.8mm;

          font-size: 8pt;

          line-height: 1.2;

        }


        /* ======================================
           PRINT
        ====================================== */

        @media print {

          html,
          body {

            width: 58mm;

            margin: 0;

            padding: 0;

          }


          .label {

            width: 58mm;

          }

        }

      </style>

    </head>


    <body>

      <div class="label">


        <!-- ==================================
             QR CODE
        ================================== -->

        <img
          class="qr"
          src="${a}"
          alt="QR Code"
          onload="window.print()"
        />


        <!-- ==================================
             NOMOR UNIT
        ================================== -->

        <div class="number">

          ${o.value.barcode}

        </div>


        <!-- ==================================
             UNIT ID
        ================================== -->

        <div class="info">

          ID: ${o.value.id}

        </div>


        <!-- ==================================
             BERAT
        ================================== -->

        <div class="info">

          Berat: ${o.value.berat}

        </div>


      </div>

    </body>

    </html>

  `),e.document.close())},M=()=>{s.value={berat:"",fotos:[],errors:{berat:"",fotos:""}},u.value=[],o.value={id:null,berat:"",barcode:"",barcode_image:""},_.value=!1};return(a,e)=>{const l=S("font-awesome-icon"),f=E,h=O;return r(),k(h,{name:"sideadmin"},{default:C(()=>[t("div",J,[t("ul",W,[t("li",H,[c(f,{to:"/admin/projects?page=1",class:"nav-link","aria-current":"page"},{default:C(()=>[c(l,{icon:["fas","mortar-pestle"],class:"me-3"}),e[1]||(e[1]=m(" Product ",-1))]),_:1})]),e[3]||(e[3]=t("li",{class:"p-2"}," / ",-1)),t("li",Y,[t("span",K,[c(l,{icon:["fas","file"],class:"me-3"}),e[2]||(e[2]=m(" New Unit ",-1))])])]),e[18]||(e[18]=t("h3",{class:"mb-4"}," New Unit ",-1)),_.value?(r(),i("div",re,[t("div",ie,[t("div",le,[e[10]||(e[10]=t("h5",{class:"card-title mb-3"}," Informasi Unit ",-1)),t("div",ne,[t("div",de,[e[7]||(e[7]=t("strong",null," Unit ID ",-1)),t("div",null,n(o.value.id),1)]),t("div",ue,[e[8]||(e[8]=t("strong",null," Berat ",-1)),t("div",null,n(o.value.berat),1)]),t("div",ce,[e[9]||(e[9]=t("strong",null," Nomor Unit ",-1)),t("div",null,n(o.value.barcode),1)])])])]),t("div",me,[t("div",be,[e[12]||(e[12]=t("h5",{class:"card-title mb-4"}," QR Code Unit ",-1)),t("div",pe,[o.value.barcode_image?(r(),i("div",ve,[t("img",{src:w(o.value.barcode_image),alt:"QR Code Unit",class:"qr-image"},null,8,fe)])):d("",!0),o.value.barcode?(r(),i("div",ge,n(o.value.barcode),1)):d("",!0),o.value.barcode_image?d("",!0):(r(),i("div",_e," QR Code image tidak tersedia dari server. ")),o.value.barcode_image?(r(),i("button",{key:3,type:"button",class:"btn btn-dark mt-3",onClick:I},[c(l,{icon:["fas","print"],class:"me-2"}),e[11]||(e[11]=m(" Cetak QR Code ",-1))])):d("",!0)])])]),t("div",he,[t("div",ye,[e[17]||(e[17]=t("h5",{class:"card-title mb-4"}," Foto Unit ",-1)),t("div",ke,[e[13]||(e[13]=t("label",{for:"mediaInput",class:"form-label"}," Pilih Foto ",-1)),t("input",{id:"mediaInput",onChange:T,type:"file",class:"form-control",accept:"image/png,image/jpeg,image/jpg"},null,32),s.value.errors.fotos?(r(),i("small",we,n(s.value.errors.fotos),1)):d("",!0),e[14]||(e[14]=t("div",{class:"form-text"}," Format JPG, JPEG, atau PNG. Maksimal 5 MB. ",-1))]),u.value.length>0?(r(),i("div",xe,[e[15]||(e[15]=t("label",{class:"form-label"}," Preview ",-1)),t("div",Ce,[(r(!0),i(q,null,z(u.value,(y,x)=>(r(),i("div",{key:x,class:"image-preview-wrapper"},[t("img",{src:y,class:"preview rounded border",alt:"Preview"},null,8,Ue),t("button",{type:"button",class:"btn btn-sm btn-danger remove-image",onClick:De=>B(x)},[c(l,{icon:["fas","xmark"]})],8,Re)]))),128))])])):d("",!0),t("div",Ne,[t("button",{type:"button",class:"btn btn-primary",disabled:s.value.fotos.length===0||v.value,onClick:P},[v.value?(r(),i("span",Be)):(r(),k(l,{key:1,icon:["fas","save"],class:"me-2"})),m(" "+n(v.value?"Menyimpan...":"Simpan Foto"),1)],8,Te),t("button",{type:"button",class:"btn btn-secondary",onClick:M},[c(l,{icon:["fas","plus"],class:"me-2"}),e[16]||(e[16]=m(" Tambah Unit Baru ",-1))])])])])])):(r(),i("div",X,[t("div",Z,[t("div",ee,[e[6]||(e[6]=t("h5",{class:"card-title mb-4"}," Create Unit ",-1)),t("form",{onSubmit:A(N,["prevent"])},[t("div",te,[e[4]||(e[4]=t("label",{for:"beratInput",class:"form-label"}," Berat ",-1)),L(t("input",{id:"beratInput","onUpdate:modelValue":e[0]||(e[0]=y=>s.value.berat=y),type:"number",step:"any",class:"form-control",placeholder:"Masukkan berat unit",required:""},null,512),[[Q,s.value.berat]]),s.value.errors.berat?(r(),i("small",se,n(s.value.errors.berat),1)):d("",!0),e[5]||(e[5]=t("div",{class:"form-text"}," Berat unit. ",-1))]),t("button",{type:"submit",class:"btn btn-primary",disabled:p.value},[p.value?(r(),i("span",oe)):(r(),k(l,{key:1,icon:["fas","plus"],class:"me-2"})),m(" "+n(p.value?"Menyimpan...":"Create Unit"),1)],8,ae)],32)])])]))])]),_:1})}}},Oe=D(Pe,[["__scopeId","data-v-cab80275"]]);export{Oe as default};
