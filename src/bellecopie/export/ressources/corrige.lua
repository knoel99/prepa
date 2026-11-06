-- Filtre pandoc des corrigés publiés (La Belle Copie) : Markdown KaTeX → LaTeX.
--
-- * alertes `> [!INDICATION|METHODE|PIEGE|JURY]` → encadrés tcolorbox titrés,
--   indications numérotées par question (remise à zéro à chaque titre de niveau ≤ 2
--   après décalage, soit `###` et au-dessus dans le Markdown) ;
-- * figures `figures/<slug>/<nom>.svg` → PDF vectoriel (converti en amont par
--   rsvg-convert), centrées, largeur ≤ \linewidth, légende = texte alt ;
-- * équations hors texte → \equationajustee{…} (réduite si elle déborde) ;
-- * rien n'est replié : le PDF s'imprime.

local TYPES = {
  INDICATION = "indication",
  METHODE = "methode",
  ["MÉTHODE"] = "methode",
  PIEGE = "piege",
  ["PIÈGE"] = "piege",
  JURY = "jury",
  NOTE = "encadrenote",
  REMARQUE = "encadrenote",
}

local indication = 0

local function latex(inlines)
  local doc = pandoc.Pandoc({ pandoc.Plain(inlines) })
  local texte = pandoc.write(doc, "latex")
  return (texte:gsub("%s+$", ""))
end

local function chemin_pdf(src)
  if src:match("^figures/.+%.svg$") then
    return (src:gsub("%.svg$", ".pdf"))
  end
  return src
end

-- Figure seule dans son paragraphe. `dans_encadre` : pas de flottant possible.
local function figure_latex(image, legende, dans_encadre)
  local src = chemin_pdf(image.src)
  local leg = latex(legende)
  local corps = "\\centering\n\\includegraphics{" .. src .. "}\n"
  if dans_encadre then
    local s = "\\par\\smallskip\n\\begin{minipage}{\\linewidth}\n" .. corps
    if leg ~= "" then
      s = s .. "\\captionof*{figure}{" .. leg .. "}\n"
    end
    return pandoc.RawBlock("latex", s .. "\\end{minipage}\\par\\smallskip")
  end
  local s = "\\begin{figure}[H]\n" .. corps
  if leg ~= "" then
    s = s .. "\\caption*{" .. leg .. "}\n"
  end
  return pandoc.RawBlock("latex", s .. "\\end{figure}")
end

local function image_de_figure(fig)
  if #fig.content ~= 1 then return nil end
  local bloc = fig.content[1]
  if (bloc.t == "Plain" or bloc.t == "Para") and #bloc.content == 1 and bloc.content[1].t == "Image" then
    return bloc.content[1]
  end
  return nil
end

local function traiter_figure(fig, dans_encadre)
  local img = image_de_figure(fig)
  if not img then return nil end
  return figure_latex(img, img.caption, dans_encadre)
end

local function Image(img)
  img.src = chemin_pdf(img.src)
  return img
end

-- Code en ligne : \texttt (listings refuse l'Unicode dans \lstinline : « → », « … »).
local function Code(c)
  local brut = pandoc.write(pandoc.Pandoc({ pandoc.Plain({ pandoc.Code(c.text) }) }), "latex")
  brut = brut:gsub("%s+$", "")
  return pandoc.RawInline("latex", brut)
end

local function Math(m)
  if m.mathtype == "DisplayMath" then
    -- \tag n'est pas permis dans une boîte : on garde alors \[ … \] tel quel.
    if m.text:find("\\tag") then
      return pandoc.RawInline("latex", "\\[" .. m.text .. "\\]")
    end
    return pandoc.RawInline("latex", "\\equationajustee{" .. m.text .. "}")
  end
  return nil
end

-- Repère `[!TYPE]` en tête du premier paragraphe d'une citation.
local function type_alerte(bq)
  local premier = bq.content[1]
  if not premier or (premier.t ~= "Para" and premier.t ~= "Plain") then return nil end
  local tete = premier.content[1]
  if not tete or tete.t ~= "Str" then return nil end
  local nom = tete.text:match("^%[!([^%]]+)%]$")
  if not nom then return nil end
  return TYPES[nom:upper()] or "encadrenote", premier
end

local function retirer_marqueur(premier)
  local contenu = premier.content
  contenu:remove(1)
  while #contenu > 0 and (contenu[1].t == "SoftBreak" or contenu[1].t == "LineBreak" or contenu[1].t == "Space") do
    contenu:remove(1)
  end
end

local function dans_encadre(blocs)
  return blocs:walk({
    Figure = function(f) return traiter_figure(f, true) end,
  })
end

local function BlockQuote(bq)
  local env, premier = type_alerte(bq)
  local blocs = bq.content
  if not env then
    blocs = dans_encadre(blocs)
    local res = pandoc.List({ pandoc.RawBlock("latex", "\\begin{quote}") })
    res:extend(blocs)
    res:insert(pandoc.RawBlock("latex", "\\end{quote}"))
    return res
  end
  retirer_marqueur(premier)
  if #premier.content == 0 then blocs:remove(1) end
  blocs = dans_encadre(blocs)
  local ouverture
  if env == "indication" then
    indication = indication + 1
    ouverture = "\\begin{indication}{" .. indication .. "}"
  else
    ouverture = "\\begin{" .. env .. "}"
  end
  local res = pandoc.List({ pandoc.RawBlock("latex", ouverture) })
  res:extend(blocs)
  res:insert(pandoc.RawBlock("latex", "\\end{" .. env .. "}"))
  return res
end

local function Header(h)
  if h.level <= 2 then indication = 0 end
  return nil
end

-- Parcours dans l'ordre du document (le compteur d'indications en dépend).
function Pandoc(doc)
  doc = doc:walk({ Math = Math, Image = Image, Code = Code })
  local blocs = pandoc.List()
  for _, b in ipairs(doc.blocks) do
    if b.t == "Header" then
      Header(b)
      blocs:insert(b)
    elseif b.t == "BlockQuote" then
      blocs:extend(BlockQuote(b))
    elseif b.t == "Figure" then
      blocs:insert(traiter_figure(b, false) or b)
    else
      blocs:insert(b)
    end
  end
  doc.blocks = blocs
  return doc
end
