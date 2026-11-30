import{_ as I,g as B,w as p,C as f,n as h,l as T,s as E,j as R,k as N,o as l,b,a as t,q as F,D as P,v as U,c as d,r as u,d as m,t as o,F as k,A as w,B as g}from"./3lh9o3Wf.js";import{_ as x}from"./B0RdrMgn.js";import{_ as S}from"./DV1QwHFt.js";import{w as A}from"./CbLPse67.js";import"./CfDHMump.js";const L={data(){return{pencacahan:[],route:R(),pagination:null,page:1,limit:10,total:0,totalBerat:0,id:"",berat_unit:0,search:"",popupDelete:!1,windowStoreInstance:A(),selectedItem:null,backendURL:E().public.backendURL}},components:{Delete:x},async mounted(){const a=Number(this.route.query.page||1),e=String(this.route.query.search||"");this.page=a,this.search=e,await this.getData(a,e),this.windowStoreInstance.loading=!1},methods:{async getData(a=1,e=this.search){try{const r=String(e||"").trim();this.page=Number(a),this.search=r;const c=await $fetch(`${this.backendURL}/api/units/pencacahan/${this.route.params.slug}`,{method:"GET",query:{page:this.page,limit:this.limit,search:r}});this.pencacahan=c.data??[],this.pagination=c.pagination??null,this.totalBerat=Number(c.total_berat??0),this.total=c.total??0,this.berat_unit=c.berat_unit??0,console.log("Total berat unit:",this.totalBerat)}catch(r){console.error("Gagal mengambil data pencacahan:",r),r?.status===403&&(T().logout(),await h("/admin/login"))}},async searchFunc(){const a=String(this.search||"").trim();this.page=1,await h({path:`/admin/units/detail_pencacahan_unit_${this.route.params.slug}`,query:{page:1,...a?{search:a}:{}}}),await this.getData(1,a)},async clearSearch(){this.search="",this.page=1,await h({path:`/admin/units/detail_pencacahan_unit_${this.route.params.slug}`,query:{page:1}}),await this.getData(1,"")},async nextPage(a){a&&(document.documentElement.scrollTop=0,document.body.scrollTop=0,await h({path:`/admin/units/detail_pencacahan_unit_${this.route.params.slug}`,query:{page:a,...this.search?{search:this.search}:{}}}),await this.getData(a,this.search))},async openDetail(a){this.selectedItem=a;const e=document.getElementById("pencacahanDetailModal");if(!e)return;(await f(()=>import("./Bez4BZSk.js"),[],import.meta.url)).Modal.getOrCreateInstance(e).show()},async closeDetail(){const a=document.getElementById("pencacahanDetailModal");a&&(await f(()=>import("./Bez4BZSk.js"),[],import.meta.url)).Modal.getOrCreateInstance(a).hide(),this.selectedItem=null},getFileUrl(a){return a?a.startsWith("http://")||a.startsWith("https://")?a:`${this.backendURL}${a}`:""},printBarcode(a){if(!a)return;if(!a.barcode_image){alert("QR Code image tidak tersedia.");return}const e=this.getFileUrl(a.barcode_image),r=a.barcode||"-",c=a.unit_barcode||"-";a.id;const s=a.berat??"-",n=globalThis.window.open("","_blank","width=400,height=600");if(!n){alert("Popup diblokir browser. Izinkan popup untuk mencetak.");return}n.document.write(`

        <!DOCTYPE html>

        <html>

        <head>

          <meta charset="UTF-8">

          <title>
            Cetak QR Code ${r}
          </title>


          <style>

            /* ======================================
               THERMAL 58MM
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

              background: white;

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
               QR CODE BESAR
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
               BARCODE / NOMOR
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
               INFO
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
              src="${e}"
              alt="QR Code"
              onload="window.print()"
            />


            <!-- ==================================
                 NOMOR PENCACAHAN
            ================================== -->

            <div class="number">

              ${r}

            </div>


            <!-- ==================================
                 UNIT BARCODE
            ================================== -->

            <div class="info">

              Unit: ${c}

            </div>


            <!-- ==================================
                 BERAT
            ================================== -->

            <div class="info">

              Berat: ${s}

            </div>


          </div>

        </body>

        </html>

      `),n.document.close()},formatBerat(a){return(Number(a)||0).toLocaleString("id-ID",{minimumFractionDigits:0,maximumFractionDigits:2})},formatDate(a){if(!a)return"-";try{const e=new Date(a);return Number.isNaN(e.getTime())?a:e.toLocaleString("id-ID",{day:"2-digit",month:"2-digit",year:"numeric",hour:"2-digit",minute:"2-digit"})}catch{return a}},deleteFunc(a){this.popupDelete=!0,this.id=a},async deleteInEmitter(){this.popupDelete=!1,globalThis.window.scrollTo(0,0),await this.getData(this.page,this.search),this.pencacahan.length===0&&this.page>1&&(this.page--,await this.nextPage(this.page))},switchClose(){this.popupDelete=!1,this.id=""}}},O={class:"row d-flex justify-content-between bd-highlight mb-3"},M={class:"text-white col-xl-8 mt-2"},q={class:"d-flex justify-content-between text-white"},j={class:"input-group"},Q={class:"col-sm-2 mt-2 text-white"},V={class:"container-fluid mt-4 text-dark table-container"},z={class:"d-flex justify-content-between align-items-center mb-3"},H={class:"d-flex align-items-center gap-4"},G={class:"mb-0"},K={class:"mb-0"},W={key:0,class:"text-muted"},Y={class:"border rounded-3 overflow-auto"},J={class:"table table-striped table-hover mb-0"},X={scope:"row"},Z={class:"text-center"},$=["onClick"],tt=["src"],et={key:1,class:"no-photo"},st={class:"fw-bold"},at={class:"text-break"},nt={class:"d-flex gap-2 align-items-center"},it=["onClick"],ot=["onClick"],lt={key:0},dt={colspan:"7",class:"text-center py-4"},rt={class:"text-muted"},ct={key:0,class:"small"},ut={class:"mt-3 mb-2"},mt={"aria-label":"Pencacahan pagination"},ht={key:0,class:"pagination justify-content-center"},pt=["disabled"],bt=["onClick"],gt=["disabled"],_t={class:"modal fade",id:"pencacahanDetailModal",tabindex:"-1","aria-labelledby":"pencacahanDetailModalLabel","aria-hidden":"true"},yt={class:"modal-dialog modal-lg modal-dialog-centered"},vt={class:"modal-content"},ft={class:"modal-header"},kt={class:"modal-body"},wt={key:0},xt={class:"row g-4"},Dt={class:"col-md-6"},Ct={class:"card h-100"},It={class:"card-body text-center"},Bt=["src"],Tt={key:1,class:"text-muted py-5"},Et={class:"col-md-6"},Rt={class:"card h-100"},Nt={class:"card-body text-center"},Ft=["src"],Pt={key:1,class:"text-muted py-4"},Ut={class:"mb-3"},St={class:"fw-bold"},At={class:"text-start border-top pt-3"},Lt={class:"mb-2"},Ot={class:"text-break"},Mt={class:"mb-2"},qt={class:"text-break"},jt={class:"mb-2"},Qt={class:"mb-2"},Vt={class:"mb-2"},zt={key:0,class:"card mt-4"},Ht={class:"card-body"},Gt={class:"row"},Kt={class:"col-md-6"},Wt={class:"text-break"},Yt={class:"col-md-6"},Jt={class:"col-md-6 mt-3"},Xt={class:"modal-footer"};function Zt(a,e,r,c,s,n){const D=x,_=S,C=N;return l(),B(C,{name:"sideadmin"},{default:p(()=>[b(D,{pesan:"mau hapus pencacahan ini ?",url:"pencacahan",id:this.id,popup:this.popupDelete,onDeleteInEmitter:n.deleteInEmitter,onToggleClose:n.switchClose},null,8,["id","popup","onDeleteInEmitter","onToggleClose"]),t("div",O,[t("div",M,[t("div",q,[t("div",j,[F(t("input",{"onUpdate:modelValue":e[0]||(e[0]=i=>s.search=i),class:"form-control",type:"search",placeholder:"Cari barcode","aria-label":"Search",onKeyup:e[1]||(e[1]=P((...i)=>n.searchFunc&&n.searchFunc(...i),["enter"]))},null,544),[[U,s.search]]),t("button",{onClick:e[2]||(e[2]=(...i)=>n.searchFunc&&n.searchFunc(...i)),class:"btn btn-outline-success",type:"button"}," Search "),s.search?(l(),d("button",{key:0,onClick:e[3]||(e[3]=(...i)=>n.clearSearch&&n.clearSearch(...i)),class:"btn btn-outline-secondary",type:"button"}," Clear ")):u("",!0)])])]),t("div",Q,[b(_,{to:"/admin/pencacahan/upload_pencacahan",class:"btn btn-lg btn-primary text-white"},{default:p(()=>[...e[9]||(e[9]=[m(" + New Pencacahan ",-1)])]),_:1})])]),t("div",V,[t("div",z,[t("div",H,[t("h3",G," Total Pencacahan: "+o(s.total),1),t("h3",K," Total Berat: "+o(n.formatBerat(s.totalBerat))+" kg dari "+o(n.formatBerat(s.berat_unit))+" KG ",1)]),s.search?(l(),d("div",W,[e[10]||(e[10]=m(" Hasil pencarian: ",-1)),t("strong",null,o(s.search),1)])):u("",!0)]),t("div",Y,[t("table",J,[e[15]||(e[15]=t("thead",null,[t("tr",null,[t("th",{scope:"col"}," No "),t("th",{scope:"col"}," Tanggal "),t("th",{scope:"col",class:"text-center"}," Foto "),t("th",{scope:"col"}," Berat "),t("th",{scope:"col"}," Barcode "),t("th",{scope:"col"}," Unit Barcode "),t("th",{scope:"col"}," Aksi ")])],-1)),t("tbody",null,[(l(!0),d(k,null,w(s.pencacahan,(i,y)=>(l(),d("tr",{key:i.id},[t("th",X,o((s.page-1)*s.limit+y+1),1),t("td",null,o(n.formatDate(i.createdAt)),1),t("td",Z,[i.foto?(l(),d("div",{key:0,class:"photo-wrapper",onClick:v=>n.openDetail(i)},[t("img",{src:n.getFileUrl(i.foto),alt:"Foto Pencacahan",class:"table-photo"},null,8,tt)],8,$)):(l(),d("div",et,[...e[11]||(e[11]=[t("span",{class:"text-muted"}," Tidak ada foto ",-1)])]))]),t("td",null,o(i.berat??"-"),1),t("td",null,[t("span",st,o(i.barcode??"-"),1)]),t("td",null,[t("span",at,o(i.unit_barcode??"-"),1)]),t("td",null,[t("div",nt,[t("button",{onClick:v=>n.openDetail(i),type:"button",class:"btn btn-sm btn-success text-white"}," Detail ",8,it),b(_,{to:`/admin/pencacahan/edit_pencacahan_${i.id}`,class:"btn btn-sm btn-primary text-white"},{default:p(()=>[...e[12]||(e[12]=[m(" Edit ",-1)])]),_:1},8,["to"]),t("button",{onClick:v=>n.deleteFunc(i.id),type:"button",class:"btn btn-sm btn-danger text-white"}," Hapus ",8,ot)])])]))),128)),s.pencacahan.length===0?(l(),d("tr",lt,[t("td",dt,[t("div",rt,[e[14]||(e[14]=t("div",{class:"mb-2"}," Tidak ada data pencacahan. ",-1)),s.search?(l(),d("div",ct,[e[13]||(e[13]=m(" Tidak ditemukan data untuk barcode: ",-1)),t("strong",null,o(s.search),1)])):u("",!0)])])])):u("",!0)])])]),t("div",ut,[t("nav",mt,[s.pagination?(l(),d("ul",ht,[t("li",{class:g(["page-item",{disabled:!s.pagination.prev}])},[t("button",{type:"button",class:"page-link",disabled:!s.pagination.prev,onClick:e[4]||(e[4]=i=>n.nextPage(s.pagination.prev))}," Previous ",8,pt)],2),(l(!0),d(k,null,w(s.pagination.nums,i=>(l(),d("li",{key:i,class:g(["page-item",{active:Number(i)===Number(s.page)}])},[t("button",{type:"button",class:"page-link",onClick:y=>n.nextPage(i)},o(i),9,bt)],2))),128)),t("li",{class:g(["page-item",{disabled:!s.pagination.next}])},[t("button",{type:"button",class:"page-link",disabled:!s.pagination.next,onClick:e[5]||(e[5]=i=>n.nextPage(s.pagination.next))}," Next ",8,gt)],2)])):u("",!0)])])]),t("div",_t,[t("div",yt,[t("div",vt,[t("div",ft,[e[16]||(e[16]=t("h5",{class:"modal-title",id:"pencacahanDetailModalLabel"}," Detail Pencacahan ",-1)),t("button",{type:"button",class:"btn-close",onClick:e[6]||(e[6]=(...i)=>n.closeDetail&&n.closeDetail(...i))})]),t("div",kt,[s.selectedItem?(l(),d("div",wt,[t("div",xt,[t("div",Dt,[t("div",Ct,[e[18]||(e[18]=t("div",{class:"card-header"}," Foto Pencacahan ",-1)),t("div",It,[s.selectedItem.foto?(l(),d("img",{key:0,src:n.getFileUrl(s.selectedItem.foto),alt:"Foto Pencacahan",class:"img-fluid rounded",style:{"max-height":"300px",width:"100%","object-fit":"contain"}},null,8,Bt)):(l(),d("div",Tt,[...e[17]||(e[17]=[t("div",{class:"mb-2"}," Belum ada foto ",-1),t("span",{class:"small"}," Silakan upload foto pada halaman edit pencacahan. ",-1)])]))])])]),t("div",Et,[t("div",Rt,[e[24]||(e[24]=t("div",{class:"card-header"}," QR Code ",-1)),t("div",Nt,[s.selectedItem.barcode_image?(l(),d("img",{key:0,src:n.getFileUrl(s.selectedItem.barcode_image),alt:"QR Code",class:"detail-qr-image"},null,8,Ft)):(l(),d("div",Pt," QR Code image tidak tersedia ")),t("div",Ut,[t("div",St,o(s.selectedItem.barcode||"-"),1)]),s.selectedItem.barcode_image?(l(),d("button",{key:2,type:"button",class:"btn btn-primary mb-3",onClick:e[7]||(e[7]=i=>n.printBarcode(s.selectedItem))}," 🖨️ Cetak QR Code ")):u("",!0),t("div",At,[t("div",Lt,[e[19]||(e[19]=t("strong",null," ID: ",-1)),t("span",Ot,o(s.selectedItem.id),1)]),t("div",Mt,[e[20]||(e[20]=t("strong",null," Unit Barcode: ",-1)),t("span",qt,o(s.selectedItem.unit_barcode??"-"),1)]),t("div",jt,[e[21]||(e[21]=t("strong",null," Berat: ",-1)),m(" "+o(s.selectedItem.berat??"-"),1)]),t("div",Qt,[e[22]||(e[22]=t("strong",null," Dibuat: ",-1)),m(" "+o(n.formatDate(s.selectedItem.createdAt)),1)]),t("div",Vt,[e[23]||(e[23]=t("strong",null," Diubah: ",-1)),m(" "+o(n.formatDate(s.selectedItem.updatedAt)),1)])])])])])]),s.selectedItem.unit?(l(),d("div",zt,[e[28]||(e[28]=t("div",{class:"card-header"}," Unit Referensi ",-1)),t("div",Ht,[t("div",Gt,[t("div",Kt,[e[25]||(e[25]=t("strong",null," Unit ID: ",-1)),t("div",Wt,o(s.selectedItem.unit.id||"-"),1)]),t("div",Yt,[e[26]||(e[26]=t("strong",null," Barcode Unit: ",-1)),t("div",null,o(s.selectedItem.unit.barcode||"-"),1)]),t("div",Jt,[e[27]||(e[27]=t("strong",null," Berat Unit: ",-1)),t("div",null,o(s.selectedItem.unit.berat??"-"),1)])])])])):u("",!0)])):u("",!0)]),t("div",Xt,[t("button",{type:"button",class:"btn btn-secondary",onClick:e[8]||(e[8]=(...i)=>n.closeDetail&&n.closeDetail(...i))}," Tutup ")])])])])]),_:1})}const ne=I(L,[["render",Zt],["__scopeId","data-v-aaf4ac02"]]);export{ne as default};
